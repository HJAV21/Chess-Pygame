# Chess

This Python chess game features an AI opponent employing the minimax algorithm. The game is implemented using the Pygame library.
***

### Board

The Board class is designed to manage a chessboard represented by a 2D list containing the chess pieces. It includes essential methods such as make_move() and unmake_move(), crucial for the implementation of algorithms like minimax. Additionally, it provides functionalities to determine if the game has ended and to evaluate the current state of the board. The evaluation method calculates the difference between the total score of the caller's pieces and that of the opponent's, a crucial aspect for AI decision-making.
***

### Chess Piece

The ChessPiece class serves as an abstract base class for all chess pieces, providing essential functionalities shared among them. It includes a method for filtering moves to prevent illegal actions, particularly those that may expose the king. Additionally, it offers mechanisms to maintain the previous state of each piece, crucial for algorithms like unmake_move() used by AI. Each chess piece also implements a get_score() function, facilitating the evaluation of the board. Scores assigned are 10 points for pawns, 20 for knights, 30 for bishops and rooks, 240 for the queen, and 1000 for the king.
***

### Compute

The Compute operates as a static entity primarily responsible for generating moves for the computer player. It offers two key methods: one for obtaining a random move and another for computing an AI move using the minimax algorithm.
***

### Frontend
This incorporates UI elements such as design, images, and the essential components of the chessboard.
***

### Logging

Enabling the log=True parameter in the constructor of the Board class triggers the Logger.py script to generate a .txt file. This file contains the minimax tree representing the decision process for the current AI move.
***