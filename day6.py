import __main__
from functools import reduce


def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day")+3:-3]
    return raw

def process_grid(file):
    rows = file.split("\n")
    skew_grid = []
    for row in rows:
        vals = row.split()
        skew_grid.append(vals)

    grid = []
    for i in range(len(skew_grid[0])):
        dis_row = [skew_grid[j][i] for j in range(len(skew_grid))]
        dis_row = [int(i) for i in dis_row[:-1]] + [dis_row[-1]]
        grid.append(dis_row)
    return grid

def process_row(row):
    operation = row.pop()
    score = 0
    if operation == "+":
        operation = lambda x, y: x + y
    elif operation == "*":
        operation = lambda x, y: x * y
    score = reduce(operation, row)
    return score

def process_grid2(file):
    rows = file.split("\n")
    final_row = rows.pop()
    max_len = max(len(i) for i in rows)

    rows = [row.ljust(max_len + 3) for row in rows]

    marks = []
    for i in range(len(final_row)):
        if final_row[i] != " ":
            marks.append(i)
    skew_grid = []
    start = marks.pop(0)
    marks.append(max_len+1)
    for mark in marks:
        skew_row = []
        for i in range(start, mark-1):
            skew_val = ""
            for row in rows:
                if i < len(row):
                    skew_val += row[i]
                else:
                    skew_val += " "
            skew_row.append(int(skew_val))
        skew_row.append(final_row[start])
        skew_grid.append(skew_row)
        start = mark
    return skew_grid

def part_one(file):
    grid = process_grid(file)
    score = 0
    for row in grid:
        score += process_row(row)
    print(score)


def part_two(file):
    grid = process_grid2(file)

    score = 0
    for row in grid:
        my_score = process_row(row)
        # print(row, my_score)
        score += my_score
    print(score)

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