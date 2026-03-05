class TicTacToeModel:
    def __init__(self):
        self.game_board = [[None for _ in range(3)] for _ in range(3)]
        self.odd_numbers = [1, 3, 5, 7, 9]
        self.even_numbers = [2, 4, 6, 8]
        self.selected_number = None
        self.current_player_turn = "odd"

    def is_cell_empty(self, row, column) -> bool:
        return self.game_board[row][column] is None
    
    def update_game_board(self, row, col, number):
        self.game_board[row][col] = number

    def get_available_numbers(self) -> list:
        if self.current_player_turn == "odd":
            return self.odd_numbers
        else:
            return self.even_numbers

    def remove_odd_number(self, number):
        self.odd_numbers.remove(number)

    def remove_even_number(self, number):
        self.even_numbers.remove(number)

    def get_selected_number(self) -> int:
        return self.selected_number
        
    def set_selected_number(self, number):
        self.selected_number = number
    
    def clear_selected_number(self):
        self.selected_number = None

    def get_current_player(self) -> str:
        return self.current_player_turn

    def switch_player_turn(self):
        if self.current_player_turn == "odd":
            self.current_player_turn = "even"
        else:
            self.current_player_turn = "odd"

    def check_for_win(self):
        size = len(self.game_board)
        lines = []

        for row in range(size):
            lines.append([(row, column) for column in range(size)])

        for column in range(size):
            lines.append([(row, column) for row in range(size)])

        lines.append([(i, i) for i in range(size)])
        lines.append([(i, size - 1 - i) for i in range(size)])

        for line in lines:
            values = [self.game_board[row][column] for row, column in line]

            if None not in values and sum(values) == 15:
                return line
        
        return None
    
    def check_for_draw(self):
        for row in self.game_board:
            if None in row:
                return False
            
        return self.check_for_win() is None
    
    def get_game_result(self):
        winning_cells = self.check_for_win()

        if winning_cells:
            return ("win", self.current_player_turn, winning_cells)

        if self.check_for_draw():
            return ("draw", None, None)

        return ("ongoing", None, None)