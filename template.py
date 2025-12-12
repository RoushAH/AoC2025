import __main__
def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day")+3:-3]
    print(raw)
    return raw

def show_grid(grid):
    print("\n\n")
    for row in grid:
        print("".join(row))

def part_one(file):
    print("\n\n","Part one!","\n")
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