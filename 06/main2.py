def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = [line.split('-') for line in raw_data.splitlines()]
    for d in data:
        d[0] = int(d[0])
        d[1] = [int(i) for i in d[1].split(',')]
    return data

class AirfieldLighting:
    all_connections: dict[int, set] = dict()
    discovered_lights = dict()
    undiscovered_lights = set()
    directions = iter([(0, 1), (1, 0), (0, -1), (-1, 0)])
    direction = next(directions)

    def __init__(self, data):
        for d in data:
            n_1 = d[0]
            for n_2 in d[1]:
                if n_1 not in self.all_connections:
                    self.all_connections[n_1] = {n_2}
                else:
                    self.all_connections[n_1].add(n_2)
                if n_2 not in self.all_connections:
                    self.all_connections[n_2] = {n_1}
                else:
                    self.all_connections[n_2].add(n_1)
        self.undiscovered_lights = set(self.all_connections.keys())

    def find_starting_point(self):
        for k in self.all_connections:
            if len(self.all_connections[k]) == 2:
                return k
        return None

    def turn_corner(self):
        direction = next(self.directions, "end")
        turned_final_corner = False
        if direction == "end":
            self.directions = iter([(0, 1), (1, 0), (0, -1), (-1, 0)])
            direction = next(self.directions)
            turned_final_corner = True
        self.direction = direction
        return turned_final_corner

    def take_step(self, current_key, next_key):
        current_position = self.discovered_lights[current_key]
        next_position = tuple(map(sum, zip(current_position, self.direction)))
        self.discovered_lights[next_key] = next_position
        self.undiscovered_lights.remove(next_key)

    def find_next_key(self, current_key):
        next_key = None
        max_discoverable_positions = 5
        current_position = self.discovered_lights[current_key]
        target_position = (current_position[0] + self.direction[0], current_position[1] + self.direction[1])
        for neighbour in self.all_connections[current_key] & self.undiscovered_lights:
            discovered_positions = [self.discovered_lights[x] for x in self.all_connections[neighbour]
                      if x in self.discovered_lights]
            if any(abs(c[0] - target_position[0]) + abs(c[1] - target_position[1]) != 1 for c in discovered_positions):
                continue
            discoverable_positions = len(self.all_connections[neighbour] & self.undiscovered_lights)
            if discoverable_positions < max_discoverable_positions:
                next_key = neighbour
                max_discoverable_positions = discoverable_positions
        return next_key, max_discoverable_positions

    def walk_through_grid(self):
        # Start at a random corner, and call it (0, 0)
        k = self.find_starting_point()
        v = (0, 0)
        self.discovered_lights[k] = v
        self.undiscovered_lights.remove(k)

        # Walk through grid by following the border, turning at corners
        while len(self.undiscovered_lights) > 1:
            next_k, neighbours = self.find_next_key(k)
            self.take_step(k, next_k)
            if neighbours == 1:
                # Corner, turn:
                self.turn_corner()
            k = next_k

    def find_middle(self):
        print(self.undiscovered_lights)

    def find_locations(self):
        print(1, self.discovered_lights[1], (47, 30))
        print(2, self.discovered_lights[2], (29, 59))
        print(3, self.discovered_lights[3], (56, 35))
        print(7, self.discovered_lights[2026])


if __name__ == "__main__":
    d = read_data("input.txt")
    a = AirfieldLighting(d)
    a.walk_through_grid()
    a.find_middle()
    a.find_locations()

