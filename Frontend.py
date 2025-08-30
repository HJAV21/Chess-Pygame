import pygame
from ChessPiece import *
from Compute import intelligent_move

#Loding Image Resources
dark_block = pygame.image.load('Images/block_dark_gray.png')
light_block = pygame.image.load('Images/block_light_gray.png')
dark_block = pygame.transform.scale(dark_block, (75, 75))
light_block = pygame.transform.scale(light_block, (75, 75))

whitePawn = pygame.image.load('Images/pawn_white.png')
whitePawn = pygame.transform.scale(whitePawn, (75, 75))
whiteRook = pygame.image.load('Images/rook_white.png')
whiteRook = pygame.transform.scale(whiteRook, (75, 75))
whiteBishop = pygame.image.load('Images/bishop_white.png')
whiteBishop = pygame.transform.scale(whiteBishop, (75, 75))
whiteKnight = pygame.image.load('Images/knight_white.png')
whiteKnight = pygame.transform.scale(whiteKnight, (75, 75))
whiteKing = pygame.image.load('Images/king_white.png')
whiteKing = pygame.transform.scale(whiteKing, (75, 75))
whiteQueen = pygame.image.load('Images/queen_white.png')
whiteQueen = pygame.transform.scale(whiteQueen, (75, 75))

blackPawn = pygame.image.load('Images/pawn_black.png')
blackPawn = pygame.transform.scale(blackPawn, (75, 75))
blackRook = pygame.image.load('Images/rook_black.png')
blackRook = pygame.transform.scale(blackRook, (75, 75))
blackBishop = pygame.image.load('Images/bishop_black.png')
blackBishop = pygame.transform.scale(blackBishop, (75, 75))
blackKnight = pygame.image.load('Images/knight_black.png')
blackKnight = pygame.transform.scale(blackKnight, (75, 75))
blackKing = pygame.image.load('Images/king_black.png')
blackKing = pygame.transform.scale(blackKing, (75, 75))
blackQueen = pygame.image.load('Images/queen_black.png')
blackQueen = pygame.transform.scale(blackQueen, (75, 75))

highlight_block = pygame.image.load('Images/block_highlight.png')
highlight_block = pygame.transform.scale(highlight_block, (75, 75))

screen = None
pygame.font.init()
font = pygame.font.SysFont('Letter Gothic Std', 30)

#Screen Properties
def initialize():
    global screen
    pygame.init()
    pygame.display.set_caption(" Chess Board")
    icon = pygame.image.load('images/icon.png')
    pygame.display.set_icon(icon)
    screen = pygame.display.set_mode((600, 650))
    screen.fill((0, 0, 0))

#Background Properties
def draw_background(board):
    block_x = 0
    for i in range(4):
        block_y = 0
        for j in range(4):
            screen.blit(light_block, (block_x, block_y))
            screen.blit(dark_block, (block_x + 75, block_y))
            screen.blit(light_block, (block_x + 75, block_y + 75))
            screen.blit(dark_block, (block_x, block_y + 75))
            block_y += 150
        block_x += 150
    step_x = 0
    step_y = pygame.display.get_surface().get_size()[0] - 75
    for i in range(8):
        for j in range(8):
            if isinstance(board[i][j], ChessPiece):
                obj = globals()[f'{board[i][j].color}{board[i][j].type}']
                screen.blit(obj, (step_x, step_y))
            step_x += 75
        step_x = 0
        step_y -= 75
    pygame.display.update()

# Function to draw text on the screen
def draw_text(text):
    # Create a surface for the text with dimensions 400x50
    s = pygame.Surface((400, 50))
    # Fill the surface with black color
    s.fill((0, 0, 0))
    # Blit (draw) the surface onto the main screen at position (100, 600)
    screen.blit(s, (100, 600))
    # Render the text with the specified font
    text_surface = font.render(text, False, (237, 237, 237))
    # Adjust the x-coordinate based on the content of the text
    if 'Draw' in text:
        x = 260
    else:
        x = 230
    # Render the text for restarting the game
    text_surface_restart = font.render('Press "Space" To Restart', False, (237, 237, 237))
    # Blit (draw) the text surfaces onto the main screen at specified positions
    screen.blit(text_surface, (x, 600))
    screen.blit(text_surface_restart, (150, 620))
    # Update the display to reflect the changes
    pygame.display.update()



# Function to start the game
def start(board):
    global screen  # Access the global variable 'screen' for drawing
    possible_piece_moves = []  # Store possible moves for the selected piece
    running = True  # Flag to control the game loop
    visible_moves = False  # Flag to indicate if valid moves are visible
    dimensions = pygame.display.get_surface().get_size()  # Get the dimensions of the display surface
    game_over = False  # Flag to indicate if the game is over
    piece = None  # Store the currently selected piece
    # If the game mode is against AI and AI is enabled, make an intelligent move
    if board.game_mode == 1 and board.ai:
        intelligent_move(board)
        draw_background(board)  # Draw the background

    while running:
        # If the game is over, display the game over text
        if game_over:
            draw_text(game_over_txt)

        # Event handling loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False  # If user quits, stop the game loop
            # If game over and space key is pressed, restart the game
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return True
            # If mouse button is clicked and game is not over
            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                # Calculate board coordinates from mouse position
                x = 7 - pygame.mouse.get_pos()[1] // 75
                y = pygame.mouse.get_pos()[0] // 75
                # If the clicked position contains a piece of the current player and it's not in possible moves
                if isinstance(board[x][y], ChessPiece) and (board.get_player_color() == board[x][y].color or not board.ai) and (x, y) not in possible_piece_moves:
                    piece = board[x][y]  # Set the selected piece
                    moves = piece.filter_moves(piece.get_moves(board), board)  # Filter valid moves for the piece
                    move_positions = []  # Store screen positions for valid moves
                    possible_piece_moves = []  # Store board positions for valid moves
                    # Convert board positions to screen positions
                    for move in moves:
                        move_positions.append((dimensions[0] - (8 - move[1]) * 75, dimensions[1] - move[0] * 75 - 125))
                        move_x = 7 - move_positions[-1][1] // 75
                        move_y = move_positions[-1][0] // 75
                        possible_piece_moves.append((move_x, move_y))
                    if visible_moves:
                        draw_background(board)  # Redraw the background
                        visible_moves = False
                    # Highlight valid move positions on the screen
                    for move in move_positions:
                        visible_moves = True
                        screen.blit(highlight_block, (move[0], move[1]))  # Draw highlight block
                        pygame.display.update()  # Update the display
                else:
                    clicked_move = (x, y)  # Store the clicked move
                    try:
                        # If the clicked move is in the list of possible moves
                        if clicked_move in possible_piece_moves:
                            board.make_move(piece, x, y)  # Make the move on the board
                            possible_piece_moves.clear()  # Clear possible moves list
                            draw_background(board)  # Redraw the background
                            # If AI is enabled, make AI move
                            if board.ai:
                                intelligent_move(board)
                                draw_background(board)  # Redraw the background
                        # Check for game over conditions
                        if board.white_won():
                            game_over = True
                            game_over_txt = 'White Wins!'
                        elif board.black_won():
                            game_over = True
                            game_over_txt = 'Black Wins!'
                        elif board.draw():
                            game_over = True
                            game_over_txt = 'Draw!'
                    except UnboundLocalError:
                        pass  # Ignore unbound local error if piece is not selected