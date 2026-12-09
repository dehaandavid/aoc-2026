def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = [line.split('-') for line in raw_data.splitlines()]
    for d in data:
        d[0] = int(d[0])
        d[1] = [int(i) for i in d[1].split(',')]
    return data

class AirfieldLighting:
    all_connections = dict()
    discovered_lights = set()

    def __init__(self, data):
        for d in data:
            n_1 = d[0]
            for n_2 in d[1]:
                if n_1 not in self.all_connections:
                    self.all_connections[n_1] = [n_2]
                else:
                    self.all_connections[n_1].append(n_2)
                if n_2 not in self.all_connections:
                    self.all_connections[n_2] = [n_1]
                else:
                    self.all_connections[n_2].append(n_1)

    def find_corners(self):
        self.discovered_lights = set()
        for k in self.all_connections:
            if len(self.all_connections[k]) == 2:
                self.discovered_lights.add(k)

    def take_step_to_center(self, n):
        next_steps = []
        for v in self.all_connections[n]:
            if v not in self.discovered_lights:
                self.discovered_lights.add(v)
                next_steps.append(v)
        if len(next_steps) > 1:
            v_0, v_1 = self.all_connections[next_steps[0]], self.all_connections[next_steps[1]]
            next_step = list(set(v_0) & set(v_1) - {n})[0]
            self.discovered_lights.add(next_step)
            return next_step
        return None

    def loop_over_corners(self):
        self.find_corners()
        next_steps_saved = self.discovered_lights.copy()
        current_step = 0
        while True:
            next_steps = next_steps_saved.copy()
            next_steps_saved = set()
            for step in next_steps:
                next_step = self.take_step_to_center(step)
                if next_step is None:
                    return current_step
                next_steps_saved.add(next_step)
                current_step = next_step


if __name__ == "__main__":
    d = read_data("input.txt")
    a = AirfieldLighting(d)
    print(a.loop_over_corners())

