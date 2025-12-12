import __main__

class Wall:
    def __init__(self, x, y, z, vert):
        self.s = min(x, y)
        self.f = max(x, y)
        self.c = z
        self.o = "|" if vert else "-"

    def __repr__(self):
        return f'[{self.s}-{self.f}, {self.c} {self.o}]'

class Rectangle:
    def __init__(self, corner_a, corner_b):
        self.a = corner_a
        self.b = corner_b
        self.area = get_area(corner_a, corner_b)
        self.center = tuple([(corner_a[0] + corner_b[0]) // 2, (corner_a[1] + corner_b[1]) // 2])

    def __repr__(self):
        return f'[{self.a}-{self.b}, {self.area}]'

def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day") + 3:-3]
    return raw


def show_grid(grid):
    print("\n\n")
    for row in grid:
        print("".join(row))


def get_pairs(file):
    rows = file.split("\n")
    rows = [i.split(",") for i in rows]
    pairs = [[int(k) for k in a] for a in rows]
    return pairs


def part_one(file):
    pairs = get_pairs(file)
    # Find the most NE and SW, then most NW and SE, then do the math
    pairs.sort(key=lambda x: x[0] + x[1])
    NE = pairs[0]
    SW = pairs[-1]
    major_score = (SW[0] + 1 - NE[0]) * (SW[1] + 1 - NE[1])
    max_x = 0
    for pair in pairs:
        if pair[0] > max_x:
            max_x = pair[0]
    pairs.sort(key=lambda x: max_x - x[0] + x[1])
    NW = pairs[0]
    SE = pairs[-1]
    minor_score = (SE[0] - NW[0] - 1) * (NW[1] - SE[1] - 1)
    print(major_score, minor_score)
    print(max(major_score, minor_score))


def get_sides(pairs):
    first = pairs[0]
    pairs.append(first)
    verts, rails = [], []

    # determine if starting H or V
    vert = False
    if pairs[0][0] == pairs[1][0]:
        vert = True

    # iterate over pairs to build walls
    for i in range(len(pairs)-1):
        a, b = pairs[i], pairs[i+1]
        if vert:
            # It's a vert
            wall = Wall(a[1], b[1], b[0], vert)
            verts.append(wall)
        else:
            wall = Wall(b[0], a[0], b[1], vert)
            rails.append(wall)
        vert = not vert
    return verts, rails

def get_area(a, b):
    x = max(a[0], b[0]) - min(a[0], b[0]) + 1
    y = max(a[1], b[1]) - min(a[1], b[1]) + 1
    return x*y

def check_center(rect, verts):
    # 1. Center must be inside polygon
    x,y = rect.center
    # print(x, y)
    vert_on = list(filter(lambda v: v.c == x and v.s <= y <= v.f, verts))
    # print("Vert on:",vert_on)
    verts_left = list(filter(lambda v: v.c < x and v.s <= y <= v.f, verts))
    # print("Vert left:",verts_left)
    if len(verts_left) % 2 == 1 or vert_on:
        return True

    return False

def check_crosses(rect, verts, rails):
    # 2. No verts or rails can be INSIDE rectangle
    corners = [rect.a, rect.b]
    t, b = min(corners[0][1], corners[1][1]), max(corners[0][1], corners[1][1])
    l, r = min(corners[0][0], corners[1][0]), max(corners[0][0], corners[1][0])
    # print(t, b, l, r)
    danger_v = list(filter(lambda v: l < v.c < r and v.s < b and v.f > t, verts))
    danger_r = list(filter(lambda h: t < h.c < b and h.s < r and h.f > l, rails))
    # print(danger_r, danger_v)
    return len(danger_v) + len(danger_r) == 0



def part_two(file):
    print("\n\n","Part two!")
    pairs = get_pairs(file)
    verts, rails = get_sides(pairs)

    # Get candidate rectongle areas, and order them by size
    rect_list = []
    for i in range(len(pairs)):
        j_from = pairs[i]
        for j in range(i + 1, len(pairs)):
            j_to = pairs[j]
            dist = get_area(j_from, j_to)
            rect = Rectangle(j_from, j_to)
            rect_list.append(rect)
    rect_list.sort(reverse=True, key=lambda r: r.area)
    print(rect_list)

    for rect in rect_list:
        # print("\n")
        # print(rect)
        # Success-tangles need 2 passes:
        # 1. Center must be inside polygon
        # 2. No verts or rails can be INSIDE rectangle
        if check_center(rect, verts) and check_crosses(rect, verts, rails):
            print("\n\nGot it!")
            print(rect.area)
            print(rect)
            break


def main():
    filename = file_name()
    with open(f"data/{filename}.txt", 'r') as f:
        data_file = f.read()
    with open(f"test/{filename}.txt", 'r') as f:
        test_file = f.read()

    part_one(test_file)
    part_one(data_file)
    part_two(test_file)
    part_two(data_file)


if __name__ == '__main__':
    main()
