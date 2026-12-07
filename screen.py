class Screen:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.cells = [""] * width * height

    def set_cell(self, x, y, char):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.cells[y * self.width + x] = char
    
    def get_cell(self, x, y) -> None | str:
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.cells[y * self.width + x]
        return None      

    def draw(self, x, y, message):
        row = y * self.width
        idx = row + x
        for pos in range(0, x):
            if self.cells[row + pos] == "":
                self.cells[row + pos] = " "
        for pos in range(0, len(message)):
            self.cells[idx + pos] = message[pos]

    def clear(self, fill=""):
        for i, _ in enumerate(self.cells):
            self.cells[i] = fill

    def display(self):
        print("\033[H")
        print(
            "\n".join(
                "".join(self.cells[row : row + self.width])
                for row in range(0, len(self.cells), self.width)
            )
        )
        print("\033[J")
