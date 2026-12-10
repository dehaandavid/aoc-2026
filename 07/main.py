def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

def half(n: int):
    return n // 2

class EmergencyShovel:
    exact_locations = dict()
    between_locations = dict()
    from_locations = dict()


    def __init__(self, data):
        for ch in data:
            key = ch[:ch.find(' is')]
            if 'at' in ch:
                self.exact_locations[key] = (int(ch[ch.find('at')+3:ch.find(',')]), int(ch[ch.find(',')+1:]))
            if 'between' in ch:
                self.between_locations[key] = [ch[ch.find('between')+8:ch.find(' and')], ch[ch.find('and')+4:]]
            if 'from' in ch:
                coordinates =  (int(ch[ch.find('is')+3:ch.find(',')]), int(ch[ch.find(',')+1:ch.find(' from')]))
                self.from_locations[key] = [coordinates, ch[ch.find('from')+5:]]

    def find_key_location(self, key):
        if key in self.exact_locations:
            return self.exact_locations[key]
        if key in self.between_locations:
            [a, b] = self.between_locations[key]
            coordinates = tuple(map(half, map(sum, zip(self.find_key_location(a), self.find_key_location(b)))))
        else:
            [c, a] = self.from_locations[key]
            coordinates = tuple(map(sum, zip(c, self.find_key_location(a))))
        # else:
        #     for other_key in self.between_locations:
        #         values = self.between_locations[other_key]
        #         print(other_key, values)
        #         if key in values:
        #             a = other_key
        #             b = values.index(key)
        #             c = values.copy().pop(b)[0]
        #             print(a,b,c)

        self.exact_locations[key] = coordinates
        return coordinates

if __name__ == "__main__":
    d = read_data("input.txt")
    e = EmergencyShovel(d)
    print(e.find_key_location('SHOVEL'))

