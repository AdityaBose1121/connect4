import numpy as np
import pygame
import sys
import math
import random

# --- Constants ---
BLUE = (29, 94, 122)
BLACK = (20, 20, 20)
GREY = (40, 40, 40)
RED = (217, 30, 24)
YELLOW = (241, 196, 15)
WHITE = (255, 255, 255)

ROW_COUNT = 6
COLUMN_COUNT = 7

PLAYER = 0
AI = 1

EMPTY = 0
PLAYER_PIECE = 1
AI_PIECE = 2

WINDOW_LENGTH = 4

# --- Game Logic ---

def create_board():
    """Creates a new Connect 4 board."""
    return np.zeros((ROW_COUNT, COLUMN_COUNT))

def drop_piece(board, row, col, piece):
    """Updates the board state with the new piece."""
    board[row][col] = piece

def is_valid_location(board, col):
    """Checks if a column is a valid location to drop a piece."""
    return board[ROW_COUNT - 1][col] == 0

def get_next_open_row(board, col):
    """Gets the next open row in a column."""
    for r in range(ROW_COUNT):
        if board[r][col] == 0:
            return r

def print_board(board):
    """Prints the board to the console for debugging."""
    print(np.flip(board, 0))

def winning_move(board, piece):
    """Checks for a winning move and returns the winning pieces' coordinates."""
    # Check horizontal locations for a win
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT):
            if board[r][c] == piece and board[r][c + 1] == piece and board[r][c + 2] == piece and board[r][c + 3] == piece:
                return [(r, c), (r, c + 1), (r, c + 2), (r, c + 3)]

    # Check vertical locations for a win
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT - 3):
            if board[r][c] == piece and board[r + 1][c] == piece and board[r + 2][c] == piece and board[r + 3][c] == piece:
                return [(r, c), (r + 1, c), (r + 2, c), (r + 3, c)]

    # Check positively sloped diagonals
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT - 3):
            if board[r][c] == piece and board[r + 1][c + 1] == piece and board[r + 2][c + 2] == piece and board[r + 3][c + 3] == piece:
                return [(r, c), (r + 1, c + 1), (r + 2, c + 2), (r + 3, c + 3)]

    # Check negatively sloped diagonals
    for c in range(COLUMN_COUNT - 3):
        for r in range(3, ROW_COUNT):
            if board[r][c] == piece and board[r - 1][c + 1] == piece and board[r - 2][c + 2] == piece and board[r - 3][c + 3] == piece:
                return [(r, c), (r - 1, c + 1), (r - 2, c + 2), (r - 3, c + 3)]
    
    return None

# --- AI Logic ---

def evaluate_window(window, piece):
    """Evaluates a window of 4 pieces for scoring."""
    score = 0
    opp_piece = PLAYER_PIECE
    if piece == PLAYER_PIECE:
        opp_piece = AI_PIECE

    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opp_piece) == 3 and window.count(EMPTY) == 1:
        score -= 4

    return score

def score_position(board, piece):
    """Scores the entire board based on the piece's position."""
    score = 0
    # Score center column
    center_array = [int(i) for i in list(board[:, COLUMN_COUNT // 2])]
    center_count = center_array.count(piece)
    score += center_count * 3
    # Score Horizontal
    for r in range(ROW_COUNT):
        row_array = [int(i) for i in list(board[r, :])]
        for c in range(COLUMN_COUNT - 3):
            window = row_array[c:c + WINDOW_LENGTH]
            score += evaluate_window(window, piece)
    # Score Vertical
    for c in range(COLUMN_COUNT):
        col_array = [int(i) for i in list(board[:, c])]
        for r in range(ROW_COUNT - 3):
            window = col_array[r:r + WINDOW_LENGTH]
            score += evaluate_window(window, piece)
    # Score positive sloped diagonal
    for r in range(ROW_COUNT - 3):
        for c in range(COLUMN_COUNT - 3):
            window = [board[r + i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)
    # Score negative sloped diagonal
    for r in range(ROW_COUNT - 3):
        for c in range(COLUMN_COUNT - 3):
            window = [board[r + 3 - i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)
    return score

def is_terminal_node(board):
    """Checks if the game has reached a terminal state (win, loss, or draw)."""
    return winning_move(board, PLAYER_PIECE) is not None or winning_move(board, AI_PIECE) is not None or len(get_valid_locations(board)) == 0

def minimax(board, depth, alpha, beta, maximizingPlayer):
    """Minimax algorithm with alpha-beta pruning to determine the best move for the AI."""
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)
    if depth == 0 or is_terminal:
        if is_terminal:
            if winning_move(board, AI_PIECE):
                return (None, 100000000000000 + depth)
            elif winning_move(board, PLAYER_PIECE):
                return (None, -10000000000000 - depth)
            else:  # Game is over, no more valid moves
                return (None, 0)
        else:  # Depth is zero
            return (None, score_position(board, AI_PIECE))
    if maximizingPlayer:
        value = -math.inf
        column = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = board.copy()
            drop_piece(b_copy, row, col, AI_PIECE)
            new_score = minimax(b_copy, depth - 1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                column = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return column, value
    else:  # Minimizing player
        value = math.inf
        column = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = board.copy()
            drop_piece(b_copy, row, col, PLAYER_PIECE)
            new_score = minimax(b_copy, depth - 1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                column = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return column, value

def get_valid_locations(board):
    """Gets a list of valid (non-full) columns."""
    valid_locations = []
    for col in range(COLUMN_COUNT):
        if is_valid_location(board, col):
            valid_locations.append(col)
    return valid_locations

# --- GUI ---

def draw_board(board, winning_pieces=None):
    """Draws the main game board and highlights winning pieces."""
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            pygame.draw.rect(screen, BLUE, (c * SQUARESIZE, r * SQUARESIZE + SQUARESIZE, SQUARESIZE, SQUARESIZE))
            pygame.draw.circle(screen, BLACK, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)

    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            if winning_pieces and (r, c) in winning_pieces:
                # Draw a highlight circle behind the winning piece
                pygame.draw.circle(screen, WHITE, (int(c * SQUARESIZE + SQUARESIZE / 2), height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS + 5)
            
            if board[r][c] == PLAYER_PIECE:
                pygame.draw.circle(screen, RED, (int(c * SQUARESIZE + SQUARESIZE / 2), height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
            elif board[r][c] == AI_PIECE:
                pygame.draw.circle(screen, YELLOW, (int(c * SQUARESIZE + SQUARESIZE / 2), height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
    pygame.display.update()

def draw_top_bar():
    """Draws the scores and turn indicator on the top bar."""
    pygame.draw.rect(screen, BLACK, (0, 0, width, SQUARESIZE))
    score_text = score_font.render(f"Human: {player_score}   AI: {ai_score}", 1, WHITE)
    screen.blit(score_text, (20, 10))

    if not game_over:
        if turn == PLAYER:
            turn_label = score_font.render("Human's Turn", 1, RED)
        else:
            turn_label = score_font.render("AI's Turn", 1, YELLOW)
        screen.blit(turn_label, (COLUMN_COUNT * SQUARESIZE - turn_label.get_width() - 20, 10))

def animate_drop(board, col, piece):
    """Animates the piece falling into the column."""
    color = RED if piece == PLAYER_PIECE else YELLOW
    final_row = get_next_open_row(board, col)
    final_y = height - int(final_row * SQUARESIZE + SQUARESIZE / 2)
    
    y = int(SQUARESIZE / 2)
    vel = 5
    while y < final_y:
        vel += 1
        y += vel
        if y > final_y:
            y = final_y

        draw_board(board)
        draw_top_bar()
        pygame.draw.circle(screen, color, (int(col * SQUARESIZE + SQUARESIZE / 2), y), RADIUS)
        pygame.display.update()
        pygame.time.wait(10)

def draw_thinking_panel_bg():
    """Draws the background for the AI thinking panel."""
    pygame.draw.rect(screen, GREY, (COLUMN_COUNT * SQUARESIZE, 0, THINKING_PANEL_WIDTH, height))
    title_text = thinking_font.render("AI Thinking...", 1, WHITE)
    screen.blit(title_text, (COLUMN_COUNT * SQUARESIZE + 20, 20))

def visualize_ai_thinking(board):
    """Shows a visual representation of the AI's move evaluation."""
    valid_locations = get_valid_locations(board)
    y_offset = 120
    
    for i, col in enumerate(valid_locations):
        draw_thinking_panel_bg()
        temp_board = board.copy()
        row = get_next_open_row(temp_board, col)
        drop_piece(temp_board, row, col, AI_PIECE)
        score = score_position(temp_board, AI_PIECE)

        move_text = small_font.render(f"Move in Col {col+1}:", 1, WHITE)
        score_text = small_font.render(f"Score = {score}", 1, YELLOW if score > 0 else WHITE)
        
        screen.blit(move_text, (COLUMN_COUNT * SQUARESIZE + 30, y_offset))
        screen.blit(score_text, (COLUMN_COUNT * SQUARESIZE + 30, y_offset + 25))
        
        pygame.draw.rect(screen, YELLOW, (col * SQUARESIZE, SQUARESIZE, SQUARESIZE, ROW_COUNT * SQUARESIZE), 3)
        pygame.display.update()
        pygame.time.wait(350)
        
        draw_board(board)
        draw_top_bar()

# --- Main Game Initialization ---
pygame.init()

SQUARESIZE = 100
THINKING_PANEL_WIDTH = 300
width = COLUMN_COUNT * SQUARESIZE + THINKING_PANEL_WIDTH
height = (ROW_COUNT + 1) * SQUARESIZE
size = (width, height)
RADIUS = int(SQUARESIZE / 2 - 5)

screen = pygame.display.set_mode(size)
pygame.display.set_caption("Connect 4 AI")

# --- Fonts ---
myfont = pygame.font.SysFont("monospace", 75)
score_font = pygame.font.SysFont("monospace", 30)
button_font = pygame.font.SysFont("monospace", 40)
thinking_font = pygame.font.SysFont("monospace", 35, bold=True)
small_font = pygame.font.SysFont("monospace", 24)

# --- Game State Variables ---
board = create_board()
game_over = False
player_score = 0
ai_score = 0
turn = random.choice([PLAYER, AI])
winning_pieces = None

draw_board(board)
draw_top_bar()

# --- Main Game Loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEMOTION:
            if not game_over:
                pygame.draw.rect(screen, BLACK, (0, 0, COLUMN_COUNT * SQUARESIZE, SQUARESIZE))
                posx = event.pos[0]
                if turn == PLAYER and posx < COLUMN_COUNT * SQUARESIZE:
                    pygame.draw.circle(screen, RED, (posx, int(SQUARESIZE / 2)), RADIUS)
                draw_top_bar()
            pygame.display.update()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_over:
                if play_again_button.collidepoint(event.pos):
                    board = create_board()
                    game_over = False
                    winning_pieces = None
                    turn = random.choice([PLAYER, AI])
                    draw_board(board)
                    draw_top_bar()
                    pygame.draw.rect(screen, GREY, (COLUMN_COUNT * SQUARESIZE, 0, THINKING_PANEL_WIDTH, height))
                continue

            # Human Player's Turn
            if turn == PLAYER and event.pos[0] < COLUMN_COUNT * SQUARESIZE:
                posx = event.pos[0]
                col = int(math.floor(posx / SQUARESIZE))

                if is_valid_location(board, col):
                    animate_drop(board, col, PLAYER_PIECE)
                    final_row = get_next_open_row(board, col)
                    drop_piece(board, final_row, col, PLAYER_PIECE)
                    
                    win = winning_move(board, PLAYER_PIECE)
                    if win:
                        winning_pieces = win
                        player_score += 1
                        game_over = True
                    elif len(get_valid_locations(board)) == 0:
                        game_over = True
                    else:
                        turn = AI
                    
                    draw_board(board, winning_pieces)
                    if game_over: pygame.time.wait(1000)
                    draw_top_bar()

    # AI's Turn
    if turn == AI and not game_over:
        draw_thinking_panel_bg()
        pygame.display.update()
        
        visualize_ai_thinking(board)
        col, minimax_score = minimax(board, 5, -math.inf, math.inf, True)

        if is_valid_location(board, col):
            animate_drop(board, col, AI_PIECE)
            final_row = get_next_open_row(board, col)
            drop_piece(board, final_row, col, AI_PIECE)

            win = winning_move(board, AI_PIECE)
            if win:
                winning_pieces = win
                ai_score += 1
                game_over = True
            elif len(get_valid_locations(board)) == 0:
                game_over = True
            else:
                turn = PLAYER

            draw_board(board, winning_pieces)
            if game_over: pygame.time.wait(1000)
            draw_top_bar()

    if game_over:
        panel_width = 500
        panel_height = 250
        panel_x = (COLUMN_COUNT * SQUARESIZE - panel_width) / 2
        panel_y = (height - panel_height) / 2
        
        panel = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 180))
        screen.blit(panel, (panel_x, panel_y))

        if winning_move(board, PLAYER_PIECE):
            label = myfont.render("Human Won!!", 1, RED)
        elif winning_move(board, AI_PIECE):
            label = myfont.render("AI Won!!", 1, YELLOW)
        else:
            label = myfont.render("It's a Draw!", 1, WHITE)
        
        label_rect = label.get_rect(center=(COLUMN_COUNT * SQUARESIZE / 2, height/2 - 40))
        screen.blit(label, label_rect)

        button_width = 300
        button_height = 70
        button_x = (COLUMN_COUNT * SQUARESIZE - button_width) / 2
        button_y = (height - button_height) / 2 + 60
        
        play_again_button = pygame.Rect(button_x, button_y, button_width, button_height)
        pygame.draw.rect(screen, BLUE, play_again_button, border_radius=15)
        
        play_again_text = button_font.render("Play Again", True, WHITE)
        text_rect = play_again_text.get_rect(center=play_again_button.center)
        screen.blit(play_again_text, text_rect)
        pygame.display.update()
