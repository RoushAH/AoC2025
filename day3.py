def do_row(row):
    answer = row[0] + row[1]
    # print(answer)
    for val in row[2:]:
        a = answer[0] + val
        b = answer[1] + val
        answer = str(max(int(a), int(b), int(answer)))
    # print(answer)
    return answer

def find_all(s, sub):
    start = 0
    while True:
        idx = s.find(sub, start)
        if idx == -1:
            break
        yield idx
        start = idx + 1

def do_row_2(row):
    score = ""
    pos = 0
    for i in range(11):
        max_val = max([int(f) for f in row[pos:-11+i]])
        score += str(max_val)
        pos = row.index(str(max_val), pos)+1
    max_val = max([int(f) for f in row[pos:]])
    score += str(max_val)
    print(score)
    return int(score)

def part_one(file):
    score = 0
    for line in file.split('\n'):
        score += int(do_row(line))
    print(score)

def part_two(file):
    score = 0
    for line in file.split('\n'):
        score += int(do_row_2(line))
    print(score)

def main():
    filename = 3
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