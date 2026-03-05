from model import TicTacToeModel
import tkinter
import random

class TicTacToeView:
    def __init__(self, model: TicTacToeModel):
        self.WINDOW_SIZE = 960
        self.GRID_SIZE = 3 # 3x3 grid
        self.CELL_SIZE = self.WINDOW_SIZE // self.GRID_SIZE
        self.PADDING = 25
        self.BACKGROUND_COLOR = "#1e1e1e"
        self.ACCENT_COLOR = "#4da6ff"

        self.model = model

        self.window = tkinter.Tk()
        self.window.geometry("960x960")
        self.window.title("Tic Tac Toe")
        self.window.resizable(False, False)

        self.canvas = tkinter.Canvas(self.window, width=self.WINDOW_SIZE, height=self.WINDOW_SIZE, bg=self.BACKGROUND_COLOR, highlightthickness=0)
        self.draw_game_board()
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.player_turn)

        self.bot_turn()

        self.window.mainloop()
         
    def draw_game_board(self):
        for i in range(1, self.GRID_SIZE):
            x = i * self.CELL_SIZE
            self.canvas.create_line(x, 0, x, self.WINDOW_SIZE, fill=self.ACCENT_COLOR, width=5)

        for i in range(1, self.GRID_SIZE):
            y = i * self.CELL_SIZE
            self.canvas.create_line(0, y, self.WINDOW_SIZE, y, fill=self.ACCENT_COLOR, width=5)

    def draw_game_over(self) -> bool:
        result, winner, winning_cells = self.model.get_game_result()

        if result == "win":
            self.highlight_winning_cells(winning_cells)
            self.open_game_over(winner)
            return True

        if result == "draw":
            self.open_game_over("Draw")
            return True

        return False

    def open_number_picker(self):
        number_picker_width = 500
        number_picker_height = 200

        main_window_x, main_window_y, main_window_width, main_window_height = self.get_main_window_info()

        number_picker = tkinter.Toplevel(self.window)
        number_picker.title("Select your number")
        number_picker.configure(bg=self.BACKGROUND_COLOR)
        number_picker.resizable(False, False)

        number_picker_x = main_window_x + (main_window_width - number_picker_width) // 2
        number_picker_y = main_window_y + (main_window_height - number_picker_height) // 2
        number_picker.geometry(f"{number_picker_width}x{number_picker_height}+{number_picker_x}+{number_picker_y}")
        number_picker.grab_set()

        current_players_numbers = self.model.get_available_numbers()
        label_text = "Choose your number"

        label = tkinter.Label(number_picker, text=label_text, bg=self.BACKGROUND_COLOR, fg="#ffffff", font=("Arial", 16))
        label.pack(pady=10)

        button_frame = tkinter.Frame(number_picker, bg=self.BACKGROUND_COLOR)
        button_frame.pack(pady=10)

        for number in current_players_numbers:
            button = tkinter.Button(button_frame, text=str(number), width=6, height=2, font=("Arial", 16), bg=self.BACKGROUND_COLOR, fg="#ffffff", command=lambda n=number: self.choose_number(n, number_picker))
            button.pack(side=tkinter.LEFT, padx=10)

    def open_game_over(self, result):
        game_over_width = 500
        game_over_height = 200

        main_window_x, main_window_y, main_window_width, main_window_height = self.get_main_window_info()

        game_over = tkinter.Toplevel(self.window)
        game_over.title("Select your number")
        game_over.configure(bg=self.BACKGROUND_COLOR)
        game_over.resizable(False, False)

        game_over_x = main_window_x + (main_window_width - game_over_width) // 2
        game_over_y = main_window_y + (main_window_height - game_over_height) // 2
        game_over.geometry(f"{game_over_width}x{game_over_height}+{game_over_x}+{game_over_y}")
        game_over.grab_set()

        if result == "Draw":
            label_text = "It's a draw!"
        else:
            label_text = f"{result.capitalize()} wins!"

        label = tkinter.Label(game_over, text=label_text, bg=self.BACKGROUND_COLOR, fg="#ffffff", font=("Arial", 24, "bold"))
        label.pack(pady=20)

        new_game_button = tkinter.Button(game_over, text="New game", width=12, height=2, font=("Arial", 16), bg=self.BACKGROUND_COLOR, fg="#ffffff", command=lambda: self.reset_game(game_over))
        new_game_button.pack(pady=10)

    def player_turn(self, event):
        # Ignore clicks during the bots turn
        if self.model.get_current_player() == "odd":
            return

        if self.model.get_selected_number() is None:
            self.open_number_picker()
            return

        column = event.x // self.CELL_SIZE
        row = event.y // self.CELL_SIZE

        if row >= self.GRID_SIZE or column >= self.GRID_SIZE:
            return

        if not self.model.is_cell_empty(row, column):
            return
        
        selected_number = self.model.get_selected_number()

        self.model.update_game_board(row, column, selected_number)
        self.model.remove_even_number(selected_number)
        self.place_number(row, column, selected_number)

        if self.draw_game_over():
            return

        self.model.switch_player_turn()
        self.model.clear_selected_number()
        self.bot_turn()

    def bot_turn(self):
        if self.model.get_current_player() != "odd":
            return

        available_numbers = self.model.get_available_numbers()
        available_tiles = []

        for row in range(self.GRID_SIZE):
            for column in range(self.GRID_SIZE):
                if self.model.is_cell_empty(row, column):
                    available_tiles.append((row, column))

        selected_number = random.choice(available_numbers)
        row, column = random.choice(available_tiles)

        self.model.update_game_board(row, column, selected_number)
        self.model.remove_odd_number(selected_number)
        self.place_number(row, column, selected_number)

        if self.draw_game_over():
            return
        
        self.model.switch_player_turn()

    def choose_number(self, number, picker_window):
        self.model.set_selected_number(number)
        picker_window.destroy()

    def place_number(self, row, column, number):
        x = column * self.CELL_SIZE + self.CELL_SIZE // 2
        y = row * self.CELL_SIZE + self.CELL_SIZE // 2
        self.canvas.create_text(x, y, text=str(number), fill=self.ACCENT_COLOR, font=("Arial", 96, "bold"))

    def highlight_winning_cells(self, winning_cells):
        for row, column in winning_cells:
            x1 = column * self.CELL_SIZE + self.PADDING
            y1 = row * self.CELL_SIZE + self.PADDING
            x2 = (column + 1) * self.CELL_SIZE - self.PADDING
            y2 = (row + 1) * self.CELL_SIZE - self.PADDING

            self.canvas.create_rectangle(x1, y1, x2, y2, outline=self.ACCENT_COLOR, width=5)

    def reset_game(self, game_over_window):
        self.model.__init__()
        self.canvas.delete("all")
        self.draw_game_board()
        game_over_window.destroy()
        self.bot_turn()

    def get_main_window_info(self):
        main_x = self.window.winfo_x()
        main_y = self.window.winfo_y()
        main_w = self.window.winfo_width()
        main_h = self.window.winfo_height()

        return main_x, main_y, main_w, main_h