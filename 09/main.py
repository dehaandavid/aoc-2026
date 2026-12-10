from itertools import count


def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Trace:
    def __init__(self, character, cost, up, down, left, right):
        self.character = character
        self.cost = cost
        self.location = None
        self.directions = []
        self.supported_directions = []
        self.up = up
        if up: self.directions.append((-1, 0))
        self.down = down
        if down: self.directions.append((1, 0))
        self.left = left
        if left: self.directions.append((0, -1))
        self.right = right
        if right: self.directions.append((0, 1))

    def __repr__(self):
        # For debugging, print class to get the character
        return self.character

    def set_location(self, c: tuple):
        self.location = c
        for direction in self.directions:
            self.supported_directions.append(tuple(map(sum, zip(self.location, direction))))

    def connects(self, c):
        if c in self.supported_directions:
            return True
        return False


class Mainboard:
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    traces = [
        Trace('#', 0, False, False, False, False),
        Trace('.', 0, True, True, True, True),
        Trace('|', 2, True, True, False, False),
        Trace('-', 3, False, False, True, True),
        Trace('F', 5, False, True, False, True),
        Trace('7', 7, False, True, True, False),
        Trace('L', 11, True, False, False, True),
        Trace('J', 13, True, False, True, False)
    ]

    def __init__(self, data):
        self.grid = dict()
        self.damaged_traces = set()
        for i, line in enumerate(data):
            for j, char in enumerate(line):
                for trace in self.traces:
                    if char == trace.character:
                        trace_copy = Trace(trace.character, trace.cost, trace.up, trace.down, trace.left, trace.right)
                        trace_copy.set_location((i, j))
                        self.grid[(i, j)] = trace_copy
                        if char == ".":
                            self.damaged_traces.add((i, j))
                        continue

    def fill_two_directions(self):
        damaged = 0
        while len(self.damaged_traces) != damaged:
            damaged = len(self.damaged_traces)
            corrected_traces = set()
            for c_damaged_trace in self.damaged_traces:
                l = []
                for direction in self.grid[c_damaged_trace].supported_directions:
                    if direction in self.grid and self.grid[direction].connects(c_damaged_trace):
                        l.append(self.grid[direction])
                        continue
                    l.append(None)
                n = len([t for t in l if t is not None])
                if n > 2:
                    for i, trace in enumerate(l):
                        if trace is not None and trace.character == ".":
                            l[i] = None
                    n = len([t for t in l if t is not None])
                if n == 2:
                    new_trace = [
                        trace for trace in self.traces if
                        trace.up == (l[0] is not None) and
                        trace.down == (l[1] is not None) and
                        trace.left == (l[2] is not None) and
                        trace.right == (l[3] is not None)
                    ][0]
                    trace = Trace(new_trace.character, new_trace.cost, new_trace.up, new_trace.down, new_trace.left, new_trace.right)
                    trace.set_location(c_damaged_trace)
                    self.grid[c_damaged_trace] = trace
                    corrected_traces.add(c_damaged_trace)
            self.damaged_traces -= corrected_traces

    def print_grid(self):
        row = 0
        print()
        for item in self.grid:
            if item[0] > row:
                print()
                row += 1
            print(self.grid[item], end="")
        print("\n")

    def calculate_cost(self):
        cost = 0
        for c in self.grid:
            cost += self.grid[c].cost*(1 + c[0] + c[1]*1000)
        return cost


if __name__ == "__main__":
    d = read_data("input.txt")
    m = Mainboard(d)
    m.fill_two_directions()
    # m.print_grid()
    print(m.calculate_cost())

