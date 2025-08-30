import operator
from itertools import product

# Parent class representing a chess piece
class ChessPiece:

    # Class variables to keep track of historical data
    eaten_pieces_history = []  # List to keep track of eaten pieces
    has_moved_history = []  # List to keep track of whether the piece has moved or not
    position_history = []  # List to keep track of previous positions

    # Constructor method to initialize a chess piece
    def __init__(self, color, x, y, unicode):
        self.moved = False  # Flag to indicate if the piece has moved
        self.color = color  # Color of the piece ('white' or 'black')
        self.x = x  # X-coordinate of the piece on the chessboard
        self.y = y  # Y-coordinate of the piece on the chessboard
        self.type = self.__class__.__name__  # Type of the chess piece
        self.unicode = unicode  # Unicode representation of the piece

    # Method to filter out moves that would put the king in check
    def filter_moves(self, moves, board):
        final_moves = moves[:]  # Make a copy of moves
        for move in moves:
            board.make_move(self, move[0], move[1], keep_history=True)  # Make the move on the board
            if board.king_is_threatened(self.color, move):  # Check if the king is threatened after the move
                final_moves.remove(move)  # Remove the move if it puts the king in check
            board.unmake_move(self)  # Undo the move on the board
        return final_moves  # Return filtered moves

    # Method to retrieve all possible moves for the piece
    def get_moves(self, board):
        pass  # This method will be overridden in child classes

    # Method to retrieve the last eaten piece
    def get_last_eaten(self):
        return self.eaten_pieces_history.pop()

    # Method to set the last eaten piece
    def set_last_eaten(self, piece):
        self.eaten_pieces_history.append(piece)

    # Method to set the position of the piece
    def set_position(self, x, y, keep_history):
        if keep_history:  # If keeping history is enabled
            self.position_history.append(self.x)  # Store the previous x-coordinate
            self.position_history.append(self.y)  # Store the previous y-coordinate
            self.has_moved_history.append(self.moved)  # Store the previous moved flag
        self.x = x  # Set the new x-coordinate
        self.y = y  # Set the new y-coordinate
        self.moved = True  # Set the moved flag to True

    # Method to revert to the previous position of the piece
    def set_old_position(self):
        position_y = self.position_history.pop()  # Retrieve the previous y-coordinate
        position_x = self.position_history.pop()  # Retrieve the previous x-coordinate
        self.y = position_y  # Set the y-coordinate to the previous value
        self.x = position_x  # Set the x-coordinate to the previous value
        self.moved = self.has_moved_history.pop()  # Retrieve the previous moved flag

    # Method to get the score of the piece (will be overridden in child classes)
    def get_score(self):
        return 0  # Default score is 0

    # Method to represent the piece as a string
    #def __repr__(self):
        #return '{}: {}|{},{}'.format(self .type, self.color, self.x, self.y)


# Class representing a pawn, inheriting from ChessPiece
class Pawn(ChessPiece):

    # Method to retrieve possible moves for the pawn
    def get_moves(self, board):
        moves = []  # List to store possible moves
        if board.game_mode == 0 and self.color == 'white' or board.game_mode == 1 and self.color == 'black':
            direction = 1  # Set the direction based on the color of the pawn
        else:
            direction = -1  # Set the direction based on the color of the pawn
        x = self.x + direction  # Calculate the potential x-coordinate for a forward move
        if board.has_empty_block(x, self.y):  # Check if the block in front is empty
            moves.append((x, self.y))  # Add the forward move
            if self.moved is False and board.has_empty_block(x + direction, self.y):
                moves.append((x + direction, self.y))  # Add a double forward move if the pawn hasn't moved yet
        if board.is_valid_move(x, self.y - 1):  # Check if a diagonal capture move is valid
            if board.has_opponent(self, x, self.y - 1):  # Check if there's an opponent's piece to capture
                moves.append((x, self.y - 1))  # Add the diagonal capture move
        if board.is_valid_move(self.x + direction, self.y + 1):  # Check if a diagonal capture move is valid
            if board.has_opponent(self, x, self.y + 1):  # Check if there's an opponent's piece to capture
                moves.append((x, self.y + 1))  # Add the diagonal capture move
        return moves  # Return possible moves

    # Method to get the score of the pawn
    def get_score(self):
        return 10  # Return the score of the pawn


class Knight(ChessPiece):
    """
    Class representing a knight chess piece, inheriting from ChessPiece.
    """

    def get_moves(self, board):
        """
        Method to retrieve possible moves for the knight.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the knight can move to.
        """
        moves = []  # List to store possible moves
        add = operator.add  # Function to add numbers
        sub = operator.sub  # Function to subtract numbers
        op_list = [(add, sub), (sub, add), (add, add), (sub, sub)]  # List of operations for knight moves
        nums = [(1, 2), (2, 1)]  # List of numbers for knight moves
        combinations = list(product(op_list, nums))  # Generate all possible combinations of operations and numbers
        for comb in combinations:
            x = comb[0][0](self.x, comb[1][0])  # Calculate the potential x-coordinate for a knight move
            y = comb[0][1](self.y, comb[1][1])  # Calculate the potential y-coordinate for a knight move
            if board.has_empty_block(x, y) or board.has_opponent(self, x, y):
                # Check if the block is empty or occupied by an opponent's piece
                moves.append((x, y))  # Add the valid move to the list of possible moves
        return moves  # Return possible moves

    def get_score(self):
        """
        Method to get the score of the knight.

        Returns:
        - score: The score assigned to the knight.
        """
        return 20  # Return the score of the knight

class Bishop(ChessPiece):
    """
    Class representing a bishop chess piece, inheriting from ChessPiece.
    """

    def get_moves(self, board):
        """
        Method to retrieve possible moves for the bishop.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the bishop can move to.
        """
        moves = []  # List to store possible moves
        add = operator.add  # Function to add numbers
        sub = operator.sub  # Function to subtract numbers
        operators = [(add, add), (add, sub), (sub, add), (sub, sub)]  # Diagonal move directions
        for ops in operators:
            for i in range(1, 9):
                x = ops[0](self.x, i)  # Calculate potential x-coordinate for diagonal move
                y = ops[1](self.y, i)  # Calculate potential y-coordinate for diagonal move
                if not board.is_valid_move(x, y) or board.has_friend(self, x, y):
                    break  # Break if move is invalid or blocked by a friendly piece
                if board.has_empty_block(x, y):
                    moves.append((x, y))  # Add empty block as a valid move
                if board.has_opponent(self, x, y):
                    moves.append((x, y))  # Add opponent's piece as a valid move
                    break  # Break after encountering opponent's piece
        return moves  # Return possible moves

    def get_score(self):
        """
        Method to get the score of the bishop.

        Returns:
        - score: The score assigned to the bishop.
        """
        return 30  # Return the score of the bishop

class Rook(ChessPiece):
    """
    Class representing a rook chess piece, inheriting from ChessPiece.
    """

    def get_moves(self, board):
        """
        Method to retrieve possible moves for the rook.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the rook can move to.
        """
        moves = []  # List to store possible moves
        moves += self.get_vertical_moves(board)  # Get vertical moves
        moves += self.get_horizontal_moves(board)  # Get horizontal moves
        return moves  # Return possible moves

    def get_vertical_moves(self, board):
        """
        Method to retrieve possible vertical moves for the rook.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the rook can move vertically.
        """
        moves = []  # List to store possible vertical moves
        for op in [operator.add, operator.sub]:  # Iterate over addition and subtraction operators
            for i in range(1, 9):  # Iterate over possible steps
                x = op(self.x, i)  # Calculate potential x-coordinate for vertical move
                if not board.is_valid_move(x, self.y) or board.has_friend(self, x, self.y):
                    break  # Break if move is invalid or blocked by a friendly piece
                if board.has_empty_block(x, self.y):
                    moves.append((x, self.y))  # Add empty block as a valid move
                if board.has_opponent(self, x, self.y):
                    moves.append((x, self.y))  # Add opponent's piece as a valid move
                    break  # Break after encountering opponent's piece
        return moves  # Return possible vertical moves

    def get_horizontal_moves(self, board):
        """
        Method to retrieve possible horizontal moves for the rook.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the rook can move horizontally.
        """
        moves = []  # List to store possible horizontal moves
        for op in [operator.add, operator.sub]:  # Iterate over addition and subtraction operators
            for i in range(1, 9):  # Iterate over possible steps
                y = op(self.y, i)  # Calculate potential y-coordinate for horizontal move
                if not board.is_valid_move(self.x, y) or board.has_friend(self, self.x, y):
                    break  # Break if move is invalid or blocked by a friendly piece
                if board.has_empty_block(self.x, y):
                    moves.append((self.x, y))  # Add empty block as a valid move
                if board.has_opponent(self, self.x, y):
                    moves.append((self.x, y))  # Add opponent's piece as a valid move
                    break  # Break after encountering opponent's piece
        return moves  # Return possible horizontal moves

    def get_score(self):
        """
        Method to get the score of the rook.

        Returns:
        - score: The score assigned to the rook.
        """
        return 30  # Return the score of the rook

class Queen(ChessPiece):
    """
    Class representing a queen chess piece, inheriting from ChessPiece.
    """

    def get_moves(self, board):
        """
        Method to retrieve possible moves for the queen.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the queen can move to.
        """
        moves = []  # List to store possible moves
        rook = Rook(self.color, self.x, self.y, self.unicode)  # Create a rook object
        bishop = Bishop(self.color, self.x, self.y, self.unicode)  # Create a bishop object
        rook_moves = rook.get_moves(board)  # Get possible moves for the rook
        bishop_moves = bishop.get_moves(board)  # Get possible moves for the bishop
        if rook_moves:
            moves.extend(rook_moves)  # Add rook moves to the list of possible moves
        if bishop_moves:
            moves.extend(bishop_moves)  # Add bishop moves to the list of possible moves
        return moves  # Return possible moves

    def get_score(self):
        """
        Method to get the score of the queen.

        Returns:
        - score: The score assigned to the queen.
        """
        return 240  # Return the score of the queen


class King(ChessPiece):
    """
    Class representing a king chess piece, inheriting from ChessPiece.
    """

    def get_moves(self, board):
        """
        Method to retrieve possible moves for the king.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the king can move to.
        """
        moves = []  # List to store possible moves
        moves += self.get_horizontal_moves(board)  # Get horizontal moves
        moves += self.get_vertical_moves(board)  # Get vertical moves
        return moves  # Return possible moves

    def get_vertical_moves(self, board):
        """
        Method to retrieve possible vertical moves for the king.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the king can move vertically.
        """
        moves = []  # List to store possible vertical moves
        for op in [operator.add, operator.sub]:  # Iterate over addition and subtraction operators
            x = op(self.x, 1)  # Calculate potential x-coordinate for vertical move
            if board.has_empty_block(x, self.y) or board.has_opponent(self, x, self.y):
                moves.append((x, self.y))  # Add empty block or opponent's piece as a valid move
            if board.has_empty_block(x, self.y + 1) or board.has_opponent(self, x, self.y + 1):
                moves.append((x, self.y + 1))  # Add empty block or opponent's piece as a valid move
            if board.has_empty_block(x, self.y - 1) or board.has_opponent(self, x, self.y - 1):
                moves.append((x, self.y - 1))  # Add empty block or opponent's piece as a valid move
        return moves  # Return possible vertical moves

    def get_horizontal_moves(self, board):
        """
        Method to retrieve possible horizontal moves for the king.

        Parameters:
        - board: The chessboard object representing the current game state.

        Returns:
        - moves: A list of tuples representing possible (x, y) coordinates where the king can move horizontally.
        """
        moves = []  # List to store possible horizontal moves
        for op in [operator.add, operator.sub]:  # Iterate over addition and subtraction operators
            y = op(self.y, 1)  # Calculate potential y-coordinate for horizontal move
            if board.has_empty_block(self.x, y) or board.has_opponent(self, self.x, y):
                moves.append((self.x, y))  # Add empty block or opponent's piece as a valid move
        return moves  # Return possible horizontal moves

    def get_score(self):
        """
        Method to get the score of the king.

        Returns:
        - score: The score assigned to the king.
        """
        return 1000  # Return the score of the king