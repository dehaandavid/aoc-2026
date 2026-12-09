def read_data(filename):
    with open(filename, 'r') as f:
        raw_data = f.read()
    data = raw_data.split()
    return data

class FancyMicrowave:

    def __init__(self):
        self.discovered_numbers = {0}
        self.buttons = set()

    def button_a(self, a):
        a = int(a)
        def button(n):
            return n*10 + a
        self.buttons.add(button)

    def button_star_a(self, a):
        a = int(a)
        def button(n):
            return n*a
        self.buttons.add(button)

    def button_slash_a(self, a):
        a = int(a)
        def button(n):
            return int(n / a)
        self.buttons.add(button)

    def button_a_to_b(self, a, b):
        def button(n):
            return int(str(n).replace(a, b))
        self.buttons.add(button)

    def button_oct(self):
        def button(n):
            return int(oct(n)[2:])
        self.buttons.add(button)

    def button_bksp(self):
        def button(n):
            return n//10
        self.buttons.add(button)

    def parse_buttons(self, data):
        for button_text in data:
            if 'bksp' in button_text:
                self.button_bksp()
            elif 'oct' in button_text:
                self.button_oct()
            elif '->' in button_text:
                a = button_text[1:button_text.find('-')]
                b = button_text[button_text.find('>')+1:-1]
                self.button_a_to_b(a, b)
            elif '/' in button_text:
                self.button_slash_a(button_text[2:-1])
            elif '*' in button_text:
                self.button_star_a(button_text[2:-1])
            else:
                self.button_a(button_text[1:-1])

    def find_discoverable_numbers(self, endless=False):
        current_stage = self.discovered_numbers.copy()
        i = 0
        while True:
            next_stage = set()
            for n in current_stage:
                for button in self.buttons:
                    m = button(n)
                    if m in self.discovered_numbers:
                        continue
                    if len(str(m)) > 4:
                        continue
                    next_stage.add(m)
                self.discovered_numbers.update(next_stage)
            if len(next_stage) == 0:
                return
            current_stage = next_stage.copy()
            i += 1
            if endless: continue
            if i == 3: break

    def find_total(self):
        return sum(self.discovered_numbers)

if __name__ == "__main__":
    d = read_data("input.txt")
    f = FancyMicrowave()
    f.parse_buttons(d)
    f.find_discoverable_numbers(False)
    print(f.find_total())
    f.find_discoverable_numbers(True)
    print(f.find_total())


