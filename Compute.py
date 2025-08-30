import math
from ChessPiece import *  # Importing all classes from a module named 'ChessPiece'
import random  # Importing the random module



# Minimax algorithm implementation with alpha-beta pruning
def minimax(board, depth, alpha, beta, max_player, save_move, data):
    # Base case: if depth is 0 or the board is terminal, return the evaluation value
    if depth == 0 or board.is_terminal():
        data[1] = board.evaluate()
        return data

    if max_player:  # If it's the maximizing player's turn
        max_eval = -math.inf  # Initialize the maximum evaluation value
        for i in range(8):
            for j in range(8):
                if isinstance(board[i][j], ChessPiece) and board[i][j].color != board.get_player_color():
                    # Iterate over opponent's pieces
                    piece = board[i][j]  # Select a piece
                    moves = piece.  filter_moves(piece.get_moves(board), board)  # Get valid moves for the piece
                    for move in moves:
                        # Iterate over valid moves for the piece
                        board.make_move(piece, move[0], move[1], keep_history=True)  # Make the move on the board
                        evaluation = minimax(board, depth - 1, alpha, beta, False, False, data)[1]  # Recursive minimax call for opponent
                        if save_move:  # If saving moves is enabled
                            if evaluation >= max_eval:  # If current evaluation is greater than or equal to max_eval
                                if evaluation > data[1]:  # If evaluation is greater than the stored best evaluation
                                    data.clear()  # Clear the data
                                    data[1] = evaluation  # Update the best evaluation
                                    data[0] = [piece, move, evaluation]  # Update the best move
                                elif evaluation == data[1]:  # If evaluation is equal to the stored best evaluation
                                    data[0].append([piece, move, evaluation])  # Add the move to the list of best moves
                        board.unmake_move(piece)  # Undo the move on the board
                        max_eval = max(max_eval, evaluation)  # Update the maximum evaluation value
                        alpha = max(alpha, evaluation)  # Update alpha
                        if beta <= alpha:  # Prune the search tree if beta is less than or equal to alpha
                            break
        return data  # Return the best move data
    else:  # If it's the minimizing player's turn
        min_eval = math.inf  # Initialize the minimum evaluation value
        for i in range(8):
            for j in range(8):
                if isinstance(board[i][j], ChessPiece) and board[i][j].color == board.get_player_color():
                    # Iterate over current player's pieces
                    piece = board[i][j]  # Select a piece
                    moves = piece.get_moves(board)  # Get valid moves for the piece
                    for move in moves:
                        # Iterate over valid moves for the piece
                        board.make_move(piece, move[0], move[1], keep_history=True)  # Make the move on the board
                        evaluation = minimax(board, depth - 1, alpha, beta, True, False, data)[1]  # Recursive minimax call for opponent
                        board.unmake_move(piece)  # Undo the move on the board
                        min_eval = min(min_eval, evaluation)  # Update the minimum evaluation value
                        beta = min(beta, evaluation)  # Update beta
                        if beta <= alpha:  # Prune the search tree if beta is less than or equal to alpha
                            break
        return data  # Return the best move data


# Function to make an intelligent move using minimax algorithm
def intelligent_move(board):
    moves = minimax(board, board.depth, -math.inf, math.inf, True, True, [[], 0])  # Run minimax to find the best move
    if len(moves[0]) == 0:  # If there are no available moves
        return False  # Unable to make a move
    best_score = max(moves[0], key=lambda x: x[2])[2]  # Find the best score among available moves
    # Select a random move among moves with the best score
    piece_and_move = random.choice([move for move in moves[0] if move[2] == best_score])
    piece = piece_and_move[0]  # Extract the piece from the selected move
    move = piece_and_move[1]  # Extract the move from the selected move
    if isinstance(piece, ChessPiece) and len(move) > 0 and isinstance(move, tuple):
        # If piece and move are valid, make the move on the board
        board.make_move(piece, move[0], move[1])
    return True  # Move successfully made