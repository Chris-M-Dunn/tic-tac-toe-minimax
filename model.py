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