"""Small maps only. Find the highest-value walk within a step budget."""
from collections import deque

MAP = ('S..#..E',
       '.#.#.#.',
       'A..B..C',
       '.#####.',
       '.......')
ITEMS = {'A': (3, 6), 'B': (2, 5), 'C': (2, 5)}


def plan(grid, items, capacity, steps):
    if any(type(n) is not int or n < 0 for n in (capacity, steps)):
        raise ValueError('Use whole, non-negative limits')
    cells = {(r, c): ch for r, row in enumerate(grid)
             for c, ch in enumerate(row) if ch != '#'}
    for label in ['S', 'E', *items]:
        if list(cells.values()).count(label) != 1:
            raise ValueError(f'Expected exactly one {label}')
    if any(w <= 0 or v < 0 for w, v in items.values()):
        raise ValueError('Use positive weights and non-negative values')
    start = next(p for p in cells if cells[p] == 'S')
    initial = start, frozenset()
    queue = deque([(initial, 0, 0, 0)])
    parent = {initial: None}
    best, reward = None, -1
    while queue:
        state, distance, weight, value = queue.popleft()
        (r, c), bag = state
        if cells[r, c] == 'E':
            if value > reward:
                best, reward = state, value
            continue  # reaching the exit ends the walk
        if distance == steps:
            continue
        for pos in ((r+1,c), (r-1,c), (r,c+1), (r,c-1)):
            if pos not in cells:
                continue
            label = cells[pos]
            choices = [(bag, weight, value)]  # can walk straight past an item
            if label in items and label not in bag:
                w, v = items[label]
                if weight + w <= capacity:
                    choices.append((bag | {label}, weight+w, value+v))
            for cargo, load, score in choices:
                child = pos, cargo
                if child not in parent:
                    parent[child] = state
                    queue.append((child, distance+1, load, score))
    if best is None:
        return None
    walk = []
    while best is not None:
        walk.append(best)
        best = parent[best]
    return reward, walk[::-1]


def draw(walk):
    yield '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 320" width="448">'
    yield '<rect width="448" height="320" fill="#f7f5e9"/>'
    for r, row in enumerate(MAP):
        for c, ch in enumerate(row):
            if ch == '#':
                yield f'<rect x="{64*c}" y="{64*r}" width="64" height="64" fill="#193846"/>'
            elif ch != '.':
                yield f'<text x="{64*c+7}" y="{64*r+22}" font-family="sans-serif" font-size="21" fill="#152c38">{ch}</text>'
    path = 'M'+' L'.join(f'{64*c+32} {64*r+34}' for (r,c), _ in walk)
    yield f'<path d="{path}" fill="none" stroke="#128273" stroke-width="6"/>'
    yield f'<circle r="10" fill="#cb4a23"><animateMotion dur="6s" repeatCount="indefinite" path="{path}"/></circle>'
    yield '</svg>'


if __name__ == '__main__':
    from argparse import ArgumentParser
    from pathlib import Path
    parser = ArgumentParser()
    parser.add_argument('--capacity', type=int, default=4)
    parser.add_argument('--steps', type=int, default=12)
    args = parser.parse_args()
    result = plan(MAP, ITEMS, args.capacity, args.steps)
    if result is None:
        raise SystemExit('No route within budget. Previous SVG unchanged.')
    score, walk = result
    for i, (position, bag) in enumerate(walk):
        print(i, position, ''.join(sorted(bag)))
    print('Value:', score)
    Path('route.svg').write_text('\n'.join(draw(walk))+'\n', encoding='utf-8')
