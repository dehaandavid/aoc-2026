def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data
    return data

class FarmlandRobot:
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    current_position = 0

    def calculate_next_step(self, character, distance=0):
        next_position = self.pattern.index(character)
        distance += 0 if next_position > self.current_position else len(self.pattern)
        distance += next_position - self.current_position

        self.current_position = next_position
        return distance

    def calculate_distance(self, data):
        distance = 0
        for character in data:
            distance = self.calculate_next_step(character, distance)
        return distance

    def calculate_max_distance(self, data):
        # Er moet wel nog een handmatige controle gedaan worden of de letters o, y, g er uberhaupt zijn,
        # anders stopt het programma eerder en dat scheelt weer distance 1 - zie correct hieronder.
        distance = 1
        for character in self.pattern:
            distance -= 1
            distance += data.count(character)*len(self.pattern)
        return distance

    def calculate_max_distance_correct(self, data):
        adjusted_pattern = self.pattern[1:] + [self.pattern[0]]
        distance = 1
        final_character_found = False
        for character in adjusted_pattern:
            extra_distance = data.count(character)*len(self.pattern)
            if extra_distance == 0 and final_character_found == False:
                continue
            final_character_found = True
            distance += extra_distance - 1

        return distance

if __name__ == "__main__":
    d = read_data("input.txt")
    f = FarmlandRobot()
    l = f.calculate_distance(d)
    m = f.calculate_max_distance_correct(d)

    print(l, m)

