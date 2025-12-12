import __main__
import math


class Junction:
    def __init__(self, x, y, z, c):
        self.x = x
        self.y = y
        self.z = z
        self.pos = [self.x, self.y, self.z]
        self.circuit = c

    def name(self):
        return "{x},{y},{z}".format(x=self.x, y=self.y, z=self.z)

    def __str__(self):
        return f'<{self.x}, {self.y}, {self.z}, c{self.circuit}>'

    def __repr__(self):
        return f'({self.x}, {self.y}, {self.z} c{self.circuit})'


def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day") + 3:-3]
    return raw


def get_distance(a, b):
    return math.sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2)


def get_junctions(file):
    rows = file.split("\n")
    junctions = []
    for i, row in enumerate(rows):
        pos = [int(x) for x in row.split(",")]
        new_junc = Junction(*pos, i)
        junctions.append(new_junc)
    return junctions


def connect(a: Junction, b: Junction, junctions):
    old = b.circuit
    for junction in junctions:
        if junction.circuit == old:
            junction.circuit = a.circuit


def score_circuit_city(circuits):
    scores = [circuits[k] for k in circuits]
    scores.sort(reverse=True)
    return scores[0] * scores[1] * scores[2]


def clean(circuits):
    new = {}
    for k in circuits:
        if circuits[k] > 0:
            new[k] = circuits[k]
    return new


def part_one(file, count):
    junctions = get_junctions(file)
    # print(junctions)
    dist_dict = {}
    dist_list = []
    for i in range(len(junctions)):
        j_from = junctions[i]
        for j in range(i + 1, len(junctions)):
            j_to = junctions[j]
            dist = get_distance(j_from, j_to)
            dist_list.append(dist)
            dist_dict[dist] = [j_from, j_to]
    dist_list.sort()

    for conn in range(count):
        # print("\nConnection",conn+1)
        candidate = dist_list.pop(0)
        a, b = dist_dict[candidate]
        # print("Candidate",candidate, a, b)
        if a.circuit != b.circuit:
            connect(a, b, junctions)
    circuit_city = {i: 0 for i in range(len(junctions) + 1)}
    for i, junction in enumerate(junctions):
        # print(i, junction)
        circuit_city[junction.circuit] += 1
    circuit_city = clean(circuit_city)
    print(f"Score = {score_circuit_city(circuit_city)}")


def part_two(file):
    junctions = get_junctions(file)
    dist_dict = {}
    dist_list = []
    for i in range(len(junctions)):
        j_from = junctions[i]
        for j in range(i + 1, len(junctions)):
            j_to = junctions[j]
            dist = get_distance(j_from, j_to)
            dist_list.append(dist)
            dist_dict[dist] = [j_from, j_to]
    dist_list.sort()
    circuit_city = {i: 0 for i in range(len(junctions) + 1)}
    for i, junction in enumerate(junctions):
        # print(i, junction)
        circuit_city[junction.circuit] += 1
    circuit_city = clean(circuit_city)

    while len(circuit_city) > 2:
        candidate = dist_list.pop(0)
        a, b = dist_dict[candidate]
        # print("Candidate",candidate, a, b)
        if a.circuit != b.circuit:
            old = b.circuit
            connect(a, b, junctions)
            circuit_city[a.circuit] += circuit_city[old]
            circuit_city.pop(old)
        circuit_city = clean(circuit_city)
    print(circuit_city)

    pflag = True
    while pflag:
        candidate = dist_list.pop(0)
        a, b = dist_dict[candidate]
        if a.circuit != b.circuit:
            score = a.x * b.x
            print(score)
            pflag = False


def main():
    filename = file_name()
    with open(f"data/{filename}.txt", 'r') as f:
        data_file = f.read()
    with open(f"test/{filename}.txt", 'r') as f:
        test_file = f.read()

    part_one(test_file, 10)
    part_one(data_file, 1000)  # 1994 TOO LOW
    part_two(test_file)
    part_two(data_file)


if __name__ == '__main__':
    main()
