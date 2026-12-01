def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = [int(i) for i in raw_data.splitlines()]
    return data

if __name__ == "__main__":
    d = read_data("input.txt")
    s = set(d)
    m = dict()
    for value in s:
        m[value] = d.count(value)
    l = 3
    n = 1
    for i in range(l):
        # most = max(m, key=lambda k: m[k])
        most = min(m, key=lambda k: m[k])
        n *= most
        m.pop(most)
    print(n)

