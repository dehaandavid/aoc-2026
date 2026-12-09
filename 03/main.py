def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Forest:
    trees = []
    len_x = len_y = 0

    def __init__(self, data):
        self.len_y = len(data)
        self.len_x = len(data[0])

        for j, line in enumerate(data):
            for i, character in enumerate(line):
                if character == "#":
                    self.trees.append((j, i))

    def check_if_artificial(self, y_1, x_1, y_2, x_2):
        y_d = y_2 - y_1
        x_d = x_2 - x_1
        y_3, x_3 = y_1 + x_d, x_1 - y_d
        y_4, x_4 = y_2 + x_d, x_2 - y_d
        if (y_3, x_3) in self.trees and (y_4, x_4) in self.trees:
            # print('forest', (y_1, x_1), (y_2, x_2), (y_3, x_3), (y_4, x_4))
            return 1
        return 0

    def find_artificial_forests(self):
        n = 0
        for (i, tree) in enumerate(self.trees):
            for second_tree in self.trees[i+1:]:
                if second_tree[0] == tree[0]:
                    n += self.check_if_artificial(tree[0], tree[1], second_tree[0], second_tree[1])
        return n


    def find_all_artificial_forests(self):
        n = 0
        for (i, tree) in enumerate(self.trees):
            for second_tree in self.trees[i+1:]:
                if second_tree[1] > tree[1]:
                    n += self.check_if_artificial(tree[0], tree[1], second_tree[0], second_tree[1])
        return n

if __name__ == "__main__":
    d = read_data("input.txt")
    f = Forest(d)
    t = f.find_all_artificial_forests()
    print(t)


