def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.splitlines()
    return data

class ShippingContainers:

    def __init__(self, data):
        self.barcodes = data
        self.most_efficient_instructions = dict()

    def check_if_instruction_is_possible(self, barcode, size):
        instructions = [set(barcode[j::size]) for j in range(size)]
        for instruction in instructions:
            if len(instruction) > 2:
                return False
            if len(instruction) == 2 and "?" not in instruction:
                return False
        return True

    def find_minimal_instructions(self, barcode):
        for size in range(1, len(barcode)):
            if self.check_if_instruction_is_possible(barcode, size):
                return size
        return len(barcode)

    def find_all_minimal_instructions(self):
        total = 0
        for barcode in self.barcodes:
            size = self.find_minimal_instructions(barcode)
            total += size
        return total

if __name__ == "__main__":
    d = read_data("input.txt")
    d = [''.join(d)]
    s = ShippingContainers(d)
    print(s.find_all_minimal_instructions())


