from collections import Counter


def is_hit_2(num):
    digs = str(num)
    for i in range(1,len(digs)//2+1):
        if len(digs) % i != 0:
            continue
        set = digs[:i]
        reps = len(digs) // i
        if digs == set * reps:
            return True
    return False

def is_hit(num):
    digs = str(num)
    if len(digs) %2 == 1:
        return False
    spilt = len(digs)//2
    return digs[:spilt] == digs[spilt:]

def part_one(file):
    ranges = file.split(',')
    answer = 0
    for spread in ranges:
        start, end = spread.split('-')
        start = int(start)
        end = int(end) + 1
        print(start, "-", end)
        for val in range(start, end):
            if is_hit(val):
                print(val)
                answer += val
    print("****",answer,"\n\n")

def part_two(file):
    ranges = file.split(',')
    answer = 0
    for spread in ranges:
        start, end = spread.split('-')
        start = int(start)
        end = int(end) + 1
        print(start, "-", end)
        for val in range(start, end):
            if is_hit_2(val):
                print(val)
                answer += val
    print("****",answer,"\n\n")

def main():
    filename = 2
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