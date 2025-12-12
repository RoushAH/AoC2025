from collections import deque

def decode_job(job):
    direction, magnitude = job[0], int(job[1:])
    return magnitude if direction == "L" else -magnitude

def decode_job_2(job):
    direction, magnitude = job[0], int(job[1:])
    return direction, magnitude

def get_dial():
    dial = deque([f for f in range(100)])
    dial.rotate(dial.index(50))
    return dial

def part_one(test_lines):
    dial = get_dial()
    zeroes = 0
    for line in test_lines:
        if dial[0] == 0:
            zeroes += 1
        dial.rotate(decode_job(line))
    print(zeroes)

def part_two(file):
    zeroes = 0
    value = 50
    print("\n\n")
    print(value)
    for line in file:
        d, m = decode_job_2(line)
        zeroes += m // 100
        m = m % 100
        if d == "L":
            if m > value > 0:
                zeroes += 1
            value = (value - m) % 100
        elif d == "R":
            if m + value > 100:
                zeroes += 1
            value = (value + m) % 100
        if value == 0:
            zeroes += 1
        # print(d, m, value, zeroes)
    print(zeroes)

def main():
    filename = 1
    with open(f"data/{filename}.txt", 'r') as f:
        data_file = f.read()
        data_lines = data_file.split('\n')
    with open(f"test/{filename}.txt", 'r') as f:
        test_file = f.read()
        test_lines = test_file.split('\n')

    part_one(test_lines)
    part_one(data_lines)
    part_two(test_lines)
    part_two(data_lines)


if __name__ == '__main__':
    main()
    #7124 too high