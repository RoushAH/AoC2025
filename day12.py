import __main__
def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day")+3:-3]
    print(raw)
    return raw

class Grid:
    def __init__(self, text):
        lw, recipe = text.split(":")
        self.l, self.w = lw.split("x")
        self.l = int(self.l)
        self.w = int(self.w)
        self.recipe = recipe.split()
        self.recipe = list(map(int, self.recipe))

    def __repr__(self):
        return f"{self.l}x{self.w}: {self.recipe}"

def process_file(file):
    shapes = []
    grids = []
    rows = file.split("\n")
    new_shape = []
    new_count = 0
    counts = []
    for i, row in enumerate(rows[:30]):
        if 0 < i%5 < 4:
            new_shape.append(row)
            new_count += row.count("#")
        elif i%5 == 4:
            shapes.append(new_shape)
            new_shape = []
            counts.append(new_count)
            new_count = 0
    for row in rows[30:]:
        grids.append(Grid(row))
    return shapes, grids, counts


def show_grid(grid):
    print("\n\n")
    for row in grid:
        print("".join(row))

def part_one(file):
    print("\n\n","Part one!","\n")
    shapes, grids, counts = process_file(file)

    score = 0
    for grid in grids:
        area_available = grid.l * grid.w
        area_needed = 0
        for i, ct in enumerate(counts):
            area_needed += ct * grid.recipe[i]
        if area_available > area_needed:
            score += 1
        print(grid, area_available, area_needed, area_needed <= area_available)
    print(score)
    pass

def part_two(file):
    print("\n\n","Part two!","\n")
    pass

def main():
    filename = file_name()
    with open(f"data/{filename}.txt", 'r') as f:
        data_file = f.read()
    with open(f"test/{filename}.txt", 'r') as f:
        test_file = f.read()

    part_one(test_file)
    part_one(data_file) #521 too high
    # part_two(test_file)
    # part_two(data_file)

if __name__ == '__main__':
    main()