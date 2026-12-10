def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class Password:
    full_string = ''

    def __init__(self, data):
        self.seed = data[0][data[0].find('Seed:')+6:]
        self.start = int(data[1][data[1].find('start:')+7:]) + 10000000 #100000000000000
        self.length = int(data[2][data[2].find('length:')+8:])
        print(self.seed, self.start, self.length)

    def generate_full_string(self):
        self.full_string = self.seed
        i = 0
        while len(self.full_string) < self.start + self.length:
            extra_string = self.full_string[i:2*i+1]
            # print(self.full_string, extra_string)
            self.full_string += extra_string[::-1]
            i+=1

    def get_password(self):
        n = 0
        for i in range(3):
            n = self.full_string.find(self.seed, n) + 1
            print(n)
        return self.full_string[self.start-1:self.start + self.length-1]

if __name__ == "__main__":
    d = read_data("input_demo.txt")
    p = Password(d)
    p.generate_full_string()
    print(p.get_password())

