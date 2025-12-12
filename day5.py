def process_file(file):
    ranges, ingredients = file.split('\n\n')
    ingredients = [int(i) for i in ingredients.split('\n')]
    ingredients.sort()
    ranges = ranges.split('\n')
    return ranges, ingredients

def merge_ranges(ranges):
    ranges = [i.split("-") for i in ranges]
    for item in ranges:
        item[0] = int(item[0])
        item[1] = int(item[1])
    ranges.sort(key = lambda x:x[0])
    rs = []
    for item in ranges:
        if not rs:
            rs.append(item)
        elif item[0] <= rs[-1][1]:
            rs[-1][1] = max(item[1], rs[-1][1])
        elif item[0] == rs[-1][1] + 1:
            rs[-1][1] = item[1]
        else:
            rs.append(item)
    print(len(rs), len(ranges))
    return rs

def part_one(file):
    ranges, ingredients = process_file(file)
    ranges = merge_ranges(ranges)
    # binary search a range
    score = 0
    for ingredient in ingredients:
        # print("\n",ingredient)
        a = 0
        b = len(ranges)-1
        while a <= b:
            c = (a + b) // 2
            # print(a, b, c, ranges[c])
            if ranges[c][0] <= ingredient <= ranges[c][1]:
                score += 1
                a = len(ranges)+2
                # print(f"Got it {ranges[c]}, {ingredient}.")
            elif ranges[c][0] < ingredient:
                # print(f"Less {ranges[c]}, {ingredient}.")
                a = c + 1
            elif ranges[c][0] > ingredient:
                # print(f"Great {ranges[c]}, {ingredient}.")
                b = c - 1
    print(score)

def part_two(file):
    ranges, ingredients = process_file(file)
    ranges = merge_ranges(ranges)
    range_sizes = list(map(lambda x: x[1] - x[0] + 1, ranges))
    print(range_sizes)
    score = sum(range_sizes)
    print(score)
    if score >= 357907198933911:
        print("Invalid, too high")

def main():
    filename = 5
    with open(f"data/{filename}.txt", 'r') as f:
        data_file = f.read()
    with open(f"test/{filename}.txt", 'r') as f:
        test_file = f.read()

    part_one(test_file)
    part_one(data_file) # 826 LOW
    part_two(test_file)
    part_two(data_file) # 357907198933911 too high

if __name__ == '__main__':
    main()