import __main__
from functools import lru_cache


def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day")+3:-3]
    print(raw)
    return raw

plan = {}

def show_grid(grid):
    print("\n\n")
    for row in grid:
        print("".join(row))

def make_dict(file):
    global plan
    out = {}
    for row in file.split("\n"):
        cell, tail = row.split(":")
        tail = tail.strip()
        tail = tail.split()
        out[cell] = tail
    plan = out

def explore(cell):
    if cell == "out":
        return 1
    out = 0
    for new in plan[cell]:
        out += explore(new)
    return out

def part_one(file):
    print("\n","Part one!","\n")
    make_dict(file)
    print(explore("you"))

@lru_cache(maxsize=None)
def explore_2(cell: str, fft: bool=False, dac: bool=False):
    if cell == "out":
        return 1 if fft and dac else 0
    out = 0
    for new in plan[cell]:
        if new == "fft":
            out += explore_2(new, True, dac)
        elif new == "dac":
            out += explore_2(new, fft, True)
        else:
            out += explore_2(new, fft, dac)
    return out

def part_two(file):
    print("\n","Part two!","\n")
    make_dict(file)
    print(plan)
    print(explore_2("svr"))
    pass

def main():
    filename = file_name()
    with open(f"data/{filename}.txt", 'r') as f:
        data_file = f.read()
    with open(f"test/{filename}.txt", 'r') as f:
        test_file = f.read()

    # part_one(test_file)
    part_one(data_file)
    # part_two(test_file)
    part_two(data_file)

if __name__ == '__main__':
    main()