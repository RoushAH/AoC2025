import __main__
def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day")+3:-3]
    return raw

def part_one(file):
    rows = file.split("\n")
    xpos = rows[0].index("S")
    beams = {xpos}
    score = 0
    for i in range(1,len(rows)):
        new_beams = set()
        for j in beams:
            if rows[i][j] == ".":
                new_beams.update([j])
            elif rows[i][j] == "^":
                score += 1
                new_beams.update([j-1, j+1])
        # print(i, rows[i], beams, new_beams, score)
        beams = new_beams
    print(score)


def part_two(file):
    rows = file.split("\n")
    xpos = rows[0].index("S")
    tachyons = [0 for i in range(len(rows[0]))]
    tachyons[xpos] = 1
    score = 0
    for i in range(1,len(rows)):
        print(i,"/",len(rows))
        if "^" in rows[i]:
            new_beams = [0 for i in range(len(rows[0]))]
            for j in range(len(tachyons)):
                if tachyons[j] > 0:
                    if rows[i][j] == ".":
                        new_beams[j] += tachyons[j]
                    elif rows[i][j] == "^":
                        new_beams[j-1] += tachyons[j]
                        new_beams[j+1] += tachyons[j]
            tachyons = new_beams
    print(sum(tachyons))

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