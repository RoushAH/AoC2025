def count_neighbours(grid, i, j):
    count = 0
    for x in range(-1, 2):
        for y in range(-1, 2):
            if x == 0 and y == 0:
                continue
            if x+i < 0 or y+j < 0:
                continue
            try:
                if grid[y+j][x+i] == "@":
                    count += 1
            except IndexError:
                pass
    return count

def part_one(file):
    grid = [[item for item in row] for row in file.split("\n")]
    score = 0
    for j in range(len(grid)):
        for i in range(len(grid[j])):
            if grid[j][i] == "@":
                neighbours = count_neighbours(grid, i, j)
                # print(i, j, grid[j][i], neighbours)
                if neighbours < 4:
                    score += 1
    print(score)

def part_two(file):
    grid = [[item for item in row] for row in file.split("\n")]
    grid2 = [["." for item in row] for row in grid]
    score = 0
    pflag = True
    while pflag:
        for j in range(len(grid)):
            for i in range(len(grid[j])):
                if grid[j][i] == "@":
                    neighbours = count_neighbours(grid, i, j)
                    if neighbours < 4:
                        score += 1
                    else:
                        grid2[j][i] = "@"
        pflag = grid != grid2
        grid = grid2
        grid2 = [["." for item in row] for row in grid]
    print(score)

def main():
    filename = 4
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