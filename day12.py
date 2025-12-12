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
        self.recipe = recipe.split()

    def __repr__(self):
        return f"{self.l}x{self.w}: " + " ".join(self.recipe)

def process_file(file):
    shapes = []
    grids = []
    rows = file.split("\n")
    new_shape = []
    for i, row in enumerate(rows[:30]):
        if 0 < i%5 < 4:
            new_shape.append(row)
        elif i%5 == 4:
            shapes.append(new_shape)
            new_shape = []
    for row in rows[30:]:
        grids.append(Grid(row))
    return shapes, grids


def show_grid(grid):
    print("\n\n")
    for row in grid:
        print("".join(row))

def part_one(file):
    print("\n\n","Part one!","\n")
    shapes, grids = process_file(file)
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
    # part_one(data_file)
    # part_two(test_file)
    # part_two(data_file)

if __name__ == '__main__':
    main()