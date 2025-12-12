import __main__
from ortools.sat.python import cp_model


def file_name():
    raw = __main__.__file__
    raw = raw[raw.find("day") + 3:-3]
    print(raw)
    return raw


def show_grid(grid):
    print("\n\n")
    for row in grid:
        x = list(map(str, row))
        print("".join(x))


class Button:
    def __init__(self, text):
        self.text = text
        text = text[1:-1]
        self.switches = text.split(',')
        self.switches = list(map(int, self.switches))

    def press(self, lights):
        c = list(lights)
        for l in self.switches:
            c[l] = not c[l]
        return c

    def jolt(self, jolts):
        c = list(jolts)
        for l in self.switches:
            c[l] += 1
        return tuple(c)

    def __repr__(self):
        return f"{self.text}"


def parse(row):
    light_text = row[1:row.find("]")]
    lights = list(light_text)
    lights = list(map(lambda x: x == "#", lights))

    buttons_text = row[row.find("]") + 1:row.find("{")]
    buttons = buttons_text.split()
    buttons = list(map(lambda x: Button(x), buttons))

    jolts_text = row[row.find("{") + 1:row.find("}")]
    jolts = jolts_text.split(",")
    jolts = list(map(lambda x: int(x), jolts))
    return lights, buttons, jolts


def parse_2(row):
    jolts_text = row[row.find("{") + 1:row.find("}")]
    jolts = jolts_text.split(",")
    jolts = list(map(lambda x: int(x), jolts))

    buttons_text = row[row.find("]") + 1:row.find("{")]
    buttons_vals = buttons_text.split()
    buttons_vals = list(map(lambda x: x[1:-1], buttons_vals))
    buttons = []
    for button in buttons_vals:
        tup = [0 for _ in range(len(jolts))]
        for c in button.split(","):
            c = int(c)
            tup[c] = 1
        buttons.append(tuple(tup))
    return buttons, jolts


def part_one(file):
    print("\n\n", "Part one!", "\n")
    scores = []
    for row in file.split("\n"):
        score = 0
        target, buttons, jolts = parse(row)
        lights = [False for l in target]
        previous = {tuple(lights)}
        pflag = False
        while not pflag:
            score += 1
            new = set()
            for setting in previous:
                for button in buttons:
                    res = tuple(button.press(setting))
                    new.add(res)
            new.difference(previous)
            if tuple(target) in new:
                pflag = True
            else:
                previous.update(new)
        scores.append(score)
    print(f"Result: {sum(scores)}")


def part_two(file):
    print("\n\n", "Part two!", "\n")
    scores = []
    for row in file.split("\n"):
        buttons, target = parse_2(row)
        max_press = max(target)
        B = [[] for _ in range(len(buttons[0]))]
        for button in buttons:
            for i, c in enumerate(button):
                B[i].append(c)
        show_grid(B)
        print(target)
        n = len(B[0])

        m = cp_model.CpModel()
        x = [m.NewIntVar(0, max_press * 2, f"x{i}") for i in range(n)]
        for r in range(len(B)):
            m.Add(sum(B[r][i] * x[i] for i in range(n)) == target[r])

        m.Minimize(sum(x))

        solver = cp_model.CpSolver()
        status = solver.Solve(m)
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            print([solver.Value(v) for v in x], "min sum =", solver.ObjectiveValue())
        scores.append(int(solver.ObjectiveValue()))
    print(f"Result: {sum(scores)} {scores}")
    if sum(scores) <= 15814:
        print("INVALID, too low")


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
    """
    Plan of attack, for part 1:
    Parse and whatnot (bool array lights, [int arrays] buttons, int array jolts)
    {lights} previous
    {lights} current
    Then iterate:
        new = lights for each possible button for each current
        if lights in previous, ditch -- current.difference(previous)
        if winner in lights, exit
        extend previous with current
        current = new
        
    Part 2:
    This is linear programming
    We need to rebuild buttons as tuple(bool),
    then n*a + m*b + ... = jolts 
    """
