import Frontend
from Board import *



if __name__ == '__main__':
    keep_playing = True  # Variable to control the main game loop

    # Create a new chessboard with specific settings
    board = Board(game_mode=0, ai=True, depth=1, log=True)  # game_mode: 0 for whites down, 1 for blacks down

    while keep_playing:
        Frontend.initialize()  # Initialize the graphical interface
        board.place_pieces()  # Place the chess pieces on the board
        Frontend.draw_background(board)  # Draw the initial background with pieces
        keep_playing = Frontend.start(board)  # Start the game and update the game status
