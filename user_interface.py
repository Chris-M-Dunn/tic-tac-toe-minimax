import tkinter

class UserInterface:
    def __init__(self):
        self.WINDOW_SIZE = 960
        self.GRID_SIZE = 3 # 3x3 grid
        self.CELL_SIZE = self.WINDOW_SIZE // self.GRID_SIZE
        self.PADDING = 25
        self.BACKGROUND_COLOR = "#1e1e1e"
        self.ACCENT_COLOR = "#4da6ff"

        self.board = [[None for _ in range(self.GRID_SIZE)] for _ in range(self.GRID_SIZE)]
        self.current_player = "X"

        self.window = tkinter.Tk()
        self.window.geometry("960x960")
        self.window.title("Tic Tac Toe")
        self.window.resizable(False, False)

        self.canvas = tkinter.Canvas(self.window, width=self.WINDOW_SIZE, height=self.WINDOW_SIZE, bg=self.BACKGROUND_COLOR, highlightthickness=0)
        self.draw_game_board()
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.handle_click)

        self.window.mainloop()
         
    def draw_game_board(self):
        # Draw vertical lines
        for i in range(1, self.GRID_SIZE):
            x = i * self.CELL_SIZE
            self.canvas.create_line(x, 0, x, self.WINDOW_SIZE, fill=self.ACCENT_COLOR, width=5)

        # Draw horizontal lines
        for i in range(1, self.GRID_SIZE):
            y = i * self.CELL_SIZE
            self.canvas.create_line(0, y, self.WINDOW_SIZE, y, fill=self.ACCENT_COLOR, width=5)

    def draw_x(self, row, column):
        x1 = column * self.CELL_SIZE + self.PADDING
        y1 = row * self.CELL_SIZE + self.PADDING

        x2 = (column + 1) * self.CELL_SIZE - self.PADDING
        y2 = (row + 1) * self.CELL_SIZE - self.PADDING

        self.canvas.create_line(x1, y1, x2, y2, fill=self.ACCENT_COLOR, width=5)
        self.canvas.create_line(x1, y2, x2, y1, fill=self.ACCENT_COLOR, width=5)

    def draw_o(self, row, column):
        x1 = column * self.CELL_SIZE + self.PADDING
        y1 = row * self.CELL_SIZE + self.PADDING

        x2 = (column + 1) * self.CELL_SIZE - self.PADDING
        y2 = (row + 1) * self.CELL_SIZE - self.PADDING

        self.canvas.create_oval(x1, y1, x2, y2, outline=self.ACCENT_COLOR, width=5)

    def handle_click(self, event):
        column = event.x // self.CELL_SIZE
        row = event.y // self.CELL_SIZE

        if self.board[row][column] is not None:
            return
        
        self.board[row][column] = self.current_player

        if self.current_player == "X":
            self.draw_x(row, column)
            self.current_player = "O"
        else:
            self.draw_o(row, column)
            self.current_player = "X"