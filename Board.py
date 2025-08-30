from ChessPiece import *
#from copy import deepcopy

class Board:
    whites = []  # List to store white pieces
    blacks = []  # List to store black pieces

    def __init__(self, game_mode, ai=False, depth=2, log=False):
        """
        Initializes the Board object.

        Args:
        - game_mode: An integer representing the game mode.
        - ai: A boolean indicating whether AI is enabled.
        - depth: An integer representing the depth of AI search.
        - log: A boolean indicating whether to log game actions.
        """
        self.board = []  # The 2D array representing the game board
        self.game_mode = game_mode  # Game mode: 0 for whites down, blacks up
        self.depth = depth  # Depth of AI search
        self.ai = ai  # Indicates if AI is enabled
        self.log = log  # Indicates if logging is enabled

    def initialize_board(self):
        """Initializes the game board with empty blocks."""
        for i in range(8):
            self.board.append(['empty-block' for _ in range(8)])

    def place_pieces(self):
        """Places the chess pieces on the board."""
        self.board.clear()  # Clear the board
        self.whites.clear()  # Clear the list of white pieces
        self.blacks.clear()  # Clear the list of black pieces
        self.initialize_board()  # Initialize the board with empty blocks

        # Place white pieces on the board
        self.whiteKing = King('white', 0, 4, '\u265A')
        for j in range(8):
            self[1][j] = Pawn('white', 1, j, '\u265F')
        self[0][0] = Rook('white', 0, 0, '\u265C')
        self[0][7] = Rook('white', 0, 7, '\u265C')
        self[0][1] = Knight('white', 0, 1, '\u265E')
        self[0][6] = Knight('white', 0, 6, '\u265E')
        self[0][2] = Bishop('white', 0, 2, '\u265D')
        self[0][5] = Bishop('white', 0, 5, '\u265D')
        self[0][3] = Queen('white', 0, 3, '\u265B')
        self[0][4] = self.whiteKing

        # Place black pieces on the board
        self.blackKing = King('black', 7, 4, '\u2654')
        for j in range(8):
            self[6][j] = Pawn('black', 6, j, '\u2659')
        self[7][0] = Rook('black', 7, 0, '\u2656')
        self[7][7] = Rook('black', 7, 7, '\u2656')
        self[7][1] = Knight('black', 7, 1, '\u2658')
        self[7][6] = Knight('black', 7, 6, '\u2658')
        self[7][2] = Bishop('black', 7, 2, '\u2657')
        self[7][5] = Bishop('black', 7, 5, '\u2657')
        self[7][3] = Queen('black', 7, 3, '\u2655')
        self[7][4] = self.blackKing

        self.save_pieces()  # Save the pieces to the respective lists

        if self.game_mode != 0:
            self.reverse()  # Reverse the board if needed

    def save_pieces(self):
        """Saves the pieces to the respective lists."""
        for i in range(8):
            for j in range(8):
                if isinstance(self[i][j], ChessPiece):
                    if self[i][j].color == 'white':
                        self.whites.append(self[i][j])
                    else:
                        self.blacks.append(self[i][j])

    def make_move(self, piece, x, y, keep_history=False):
        """
        Moves a chess piece to the specified position.

        Args:
        - piece: The chess piece to be moved.
        - x: The x-coordinate of the destination position.
        - y: The y-coordinate of the destination position.
        - keep_history: A boolean indicating whether to keep move history.
        """
        old_x = piece.x
        old_y = piece.y
        if keep_history:
            self.board[old_x][old_y].set_last_eaten(self.board[x][y])
        else:
            if isinstance(self.board[x][y], ChessPiece):
                if self.board[x][y].color == 'white':
                    self.whites.remove(self.board[x][y])
                else:
                    self.blacks.remove(self.board[x][y])
        self.board[x][y] = self.board[old_x][old_y]
        self.board[old_x][old_y] = 'empty-block'
        self.board[x][y].set_position(x, y, keep_history)

    def unmake_move(self, piece):
        """Reverts a move made by a chess piece."""
        x = piece.x
        y = piece.y
        self.board[x][y].set_old_position()
        old_x = piece.x
        old_y = piece.y
        self.board[old_x][old_y] = self.board[x][y]
        self.board[x][y] = piece.get_last_eaten()

    def reverse(self):
        """
        Reverses the board and updates piece positions if the game mode is not default.

        Reverses the order of rows in the board array to reflect a change in perspective
        if the game mode is not default (0: whites down, blacks up). It also updates the
        x and y coordinates of the pieces accordingly.

        """
        self.board = self.board[::-1]  # Reverse the order of rows in the board array
        for i in range(8):
            for j in range(8):
                if isinstance(self.board[i][j], ChessPiece):
                    piece = self.board[i][j]
                    piece.x = i  # Update the x-coordinate of the piece
                    piece.y = j  # Update the y-coordinate of the piece

    def __getitem__(self, item):
        """
        Overrides the __getitem__ method to access elements of the board array.

        Allows accessing elements of the board array using square brackets.
        Returns the specified row of the board array.

        Args:
        - item: The index of the row to access.

        Returns:
        The specified row of the board array.
        """
        return self.board[item]

    def has_opponent(self, piece, x, y):
        """
        Checks if a specified position contains an opponent's piece.

        Args:
        - piece: The piece that is making the move.
        - x: The x-coordinate of the position to check.
        - y: The y-coordinate of the position to check.

        Returns:
        True if there is an opponent's piece at the specified position, False otherwise.
        """
        if not self.is_valid_move(x, y):
            return False
        if isinstance(self.board[x][y], ChessPiece):
            return piece.color != self[x][y].color
        return False

    def has_friend(self, piece, x, y):
        """
        Checks if a specified position contains a friendly piece.

        Args:
        - piece: The piece that is making the move.
        - x: The x-coordinate of the position to check.
        - y: The y-coordinate of the position to check.

        Returns:
        True if there is a friendly piece at the specified position, False otherwise.
        """
        if not self.is_valid_move(x, y):
            return False
        if isinstance(self[x][y], ChessPiece):
            return piece.color == self[x][y].color
        return False

    @staticmethod
    def is_valid_move(x, y):
        """
        Checks if the given coordinates represent a valid position on the board.

        Args:
        - x: The x-coordinate to check.
        - y: The y-coordinate to check.

        Returns:
        True if the position is valid, False otherwise.
        """
        return 0 <= x < 8 and 0 <= y < 8

    def has_empty_block(self, x, y):
        """
        Checks if a specified position on the board is empty.

        Args:
        - x: The x-coordinate of the position to check.
        - y: The y-coordinate of the position to check.

        Returns:
        True if the position is empty, False otherwise.
        """
        if not self.is_valid_move(x, y):
            return False
        return not isinstance(self[x][y], ChessPiece)

    def get_player_color(self):
        """
        Gets the color of the current player based on the game mode.

        Returns:
        The color of the current player ('white' or 'black').
        """
        if self.game_mode == 0:
            return 'white'
        return 'black'

    def king_is_threatened(self, color, move=None):
        """
        Checks if the king of the specified color is threatened.

        Args:
        - color: The color of the king to check ('white' or 'black').
        - move: Optional parameter representing the move being made.

        Returns:
        True if the king is threatened, False otherwise.
        """
        if color == 'white':
            enemies = self.blacks
            king = self.whiteKing
        else:
            enemies = self.whites
            king = self.blackKing
        threats = []
        for enemy in enemies:
            moves = enemy.get_moves(self)
            if (king.x, king.y) in moves:
                threats.append(enemy)
        if move and len(threats) == 1 and threats[0].x == move[0] and threats[0].y == move[1]:
            return False
        return True if len(threats) > 0 else False

    def is_terminal(self):
        """
        Checks if the game has reached a terminal state.

        Returns:
        True if the game has reached a terminal state, False otherwise.
        """
        terminal1 = self.white_won()
        terminal2 = self.black_won()
        terminal3 = self.draw()
        return terminal1 or terminal2 or terminal3

    def draw(self):
        """
        Checks if the game is drawn due to various conditions.

        Checks if the game is drawn if neither player's king is threatened and 
        neither player has any legal moves, or if the game has reached an
        insufficient material scenario.

        Returns:
        True if the game is drawn, False otherwise.
        """
        if not self.king_is_threatened('white') and not self.has_moves('white'):
            return True
        if not self.king_is_threatened('black') and not self.has_moves('black'):
            return True
        if self.insufficient_material():
            return True
        return False

    def white_won(self):
        """
        Checks if the white player has won the game.

        Returns:
        True if the white player has won, False otherwise.
        """
        if self.king_is_threatened('black') and not self.has_moves('black'):
            return True
        return False

    def black_won(self):
        """
        Checks if the black player has won the game.

        Returns:
        True if the black player has won, False otherwise.
        """
        if self.king_is_threatened('white') and not self.has_moves('white'):
            return True
        return False

    def has_moves(self, color):
        """
        Checks if the specified color has any legal moves left.

        Args:
        - color: The color of the player ('white' or 'black').

        Returns:
        True if the player has legal moves, False otherwise.
        """
        total_moves = 0
        for i in range(8):
            for j in range(8):
                if isinstance(self[i][j], ChessPiece) and self[i][j].color == color:
                    piece = self[i][j]
                    total_moves += len(piece.filter_moves(piece.get_moves(self), self))
                    if total_moves > 0:
                        return True
        return False

    def insufficient_material(self):
        """
        Checks if the game has reached an insufficient material scenario.

        Calculates the total number of knights, bishops, and other pieces for both white and black players.
        Determines if either player has insufficient material to force a checkmate, considering various scenarios.

        Returns:
        True if the game has reached an insufficient material scenario, False otherwise.
        """
        total_white_knights = 0
        total_black_knights = 0
        total_white_bishops = 0
        total_black_bishops = 0
        total_other_white_pieces = 0
        total_other_black_pieces = 0

        # Count the number of each type of piece for both white and black players
        for piece in self.whites:
            if piece.type == 'Knight':
                total_white_knights += 1
            elif piece.type == 'Bishop':
                total_white_bishops += 1
            elif piece.type != 'King':
                total_other_white_pieces += 1

        for piece in self.blacks:
            if piece.type == 'Knight':
                total_black_knights += 1
            elif piece.type == 'Bishop':
                total_black_bishops += 1
            elif piece.type != 'King':
                total_other_black_pieces += 1

        # Calculate the total number of weak pieces for both white and black players
        weak_white_pieces = total_white_bishops + total_white_knights
        weak_black_pieces = total_black_bishops + total_black_knights

        # Check various conditions for insufficient material
        if self.whiteKing and self.blackKing:
            if weak_white_pieces + total_other_white_pieces + weak_black_pieces + total_other_black_pieces == 0:
                return True
            if weak_white_pieces + total_other_white_pieces == 0:
                if weak_black_pieces == 1:
                    return True
            if weak_black_pieces + total_other_black_pieces == 0:
                if weak_white_pieces == 1:
                    return True
            if len(self.whites) == 1 and len(self.blacks) == 16 or len(self.blacks) == 1 and len(self.whites) == 16:
                return True
            if total_white_knights == weak_white_pieces + total_other_white_pieces and len(self.blacks) == 1:
                return True
            if total_black_knights == weak_black_pieces + total_other_black_pieces and len(self.whites) == 1:
                return True
            if weak_white_pieces == weak_black_pieces == 1 and total_other_white_pieces == total_other_black_pieces == 0:
                return True

    def evaluate(self):
        """
        Evaluates the current state of the board based on piece values.

        Calculates the total score for both white and black pieces on the board.
        The score is based on the value of each piece and its position on the board.

        Returns:
        The difference between the total score of black pieces and white pieces
        if the game mode is default (0: whites down, blacks up), otherwise, returns
        the difference between white and black scores.
        """
        white_points = 0
        black_points = 0
        for i in range(8):
            for j in range(8):
                if isinstance(self[i][j], ChessPiece):
                    piece = self[i][j]
                    if piece.color == 'white':
                        white_points += piece.get_score()
                    else:
                        black_points += piece.get_score()
        if self.game_mode == 0:
            return black_points - white_points
        return white_points - black_points

    #def __str__(self):
        #"""
        #Overrides the __str__ method to provide a string representation of the board.

        #Returns:
        #A string representation of the board, with each row separated by a newline character.
        #"""
        #return str(self[::-1]).replace('], ', ']\n')

    #def __repr__(self):
        #"""
        #Overrides the __repr__ method to provide a string representation of the board object.

        #Returns:
        #A string representation indicating that the object is a Board.
        #"""
        #return 'Board'

    #def unicode_array_repr(self):
        #"""
        #Returns a Unicode representation of the board with chess pieces.

        #Creates a copy of the board and replaces empty spaces with Unicode characters representing
        #empty blocks ('\u25AF'). Non-empty spaces are replaced with Unicode characters representing
        #the respective chess pieces.

        #Returns:
        #A Unicode representation of the board with chess pieces.
        #"""
        #data = deepcopy(self.board)
        #for idx, row in enumerate(self.board):
            #for i, p in enumerate(row):
                #if isinstance(p, ChessPiece):
                    #un = p.unicode
                #else:
                    #un = '\u25AF'
                #data[idx][i] = un
        #return data[::-1]

    def get_king(self, piece):
        """
        Returns the king corresponding to the given piece.

        Determines the color of the given piece and returns the respective king on the board.

        Args:
        - piece: The piece for which to retrieve the king.

        Returns:
        The king corresponding to the color of the given piece.
        """
        if piece.color == 'white':
            return self.whiteKing
        return self.blackKing