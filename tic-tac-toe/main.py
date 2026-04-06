"""GUI Tic-Tac-Toe: Human (X) vs AI (O) with optimal Minimax gameplay."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox
from typing import List, Optional, Tuple


PLAYER_HUMAN = "X"
PLAYER_AI = "O"
EMPTY = " "

WINNING_COMBINATIONS: Tuple[Tuple[int, int, int], ...] = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)

Board = List[str]


def create_board() -> Board:
    """Create and return an empty board."""
    return [EMPTY] * 9


def check_winner(board: Board) -> Optional[str]:
    """Return 'X' or 'O' if there is a winner, otherwise None."""
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]
    return None


def is_draw(board: Board) -> bool:
    """Return True when the board is full and there is no winner."""
    return EMPTY not in board and check_winner(board) is None


def available_moves(board: Board) -> List[int]:
    """Return indexes of all empty cells."""
    return [idx for idx, value in enumerate(board) if value == EMPTY]


def minimax(board: Board, is_maximizing: bool) -> int:
    """Return best score for the current board using Minimax."""
    winner = check_winner(board)
    if winner == PLAYER_AI:
        return 1
    if winner == PLAYER_HUMAN:
        return -1
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -10
        for move in available_moves(board):
            board[move] = PLAYER_AI
            score = minimax(board, False)
            board[move] = EMPTY
            best_score = max(best_score, score)
        return best_score

    best_score = 10
    for move in available_moves(board):
        board[move] = PLAYER_HUMAN
        score = minimax(board, True)
        board[move] = EMPTY
        best_score = min(best_score, score)
    return best_score


def get_best_ai_move(board: Board) -> int:
    """Return the AI's optimal move index."""
    best_score = -10
    best_move = -1

    for move in available_moves(board):
        board[move] = PLAYER_AI
        score = minimax(board, False)
        board[move] = EMPTY

        if score > best_score:
            best_score = score
            best_move = move
    return best_move


class TicTacToeGUI:
    """Tkinter GUI controller for Tic-Tac-Toe game flow."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic-Tac-Toe AI - CodSoft Task 1")
        self.root.resizable(False, False)

        self.board: Board = create_board()
        self.game_over = False

        self.status_label = tk.Label(
            self.root,
            text="Your turn (X). Click a position (1-9).",
            font=("Helvetica", 12, "bold"),
            pady=10,
        )
        self.status_label.grid(row=0, column=0, columnspan=3, sticky="nsew")

        self.buttons: List[tk.Button] = []
        for index in range(9):
            button = tk.Button(
                self.root,
                text=str(index + 1),
                font=("Helvetica", 20, "bold"),
                width=5,
                height=2,
                command=lambda idx=index: self.on_human_move(idx),
            )
            button.grid(row=(index // 3) + 1, column=index % 3, padx=4, pady=4)
            self.buttons.append(button)

        self.reset_button = tk.Button(
            self.root,
            text="New Game",
            font=("Helvetica", 11),
            command=self.reset_game,
            width=20,
        )
        self.reset_button.grid(row=4, column=0, columnspan=3, pady=(6, 10))

    def on_human_move(self, index: int) -> None:
        """Handle human click, then trigger AI move if game continues."""
        if self.game_over or self.board[index] != EMPTY:
            return

        self.make_move(index, PLAYER_HUMAN)
        if self.handle_game_end():
            return

        self.status_label.config(text="AI is thinking...")
        self.root.update_idletasks()
        self.root.after(200, self.ai_move)

    def ai_move(self) -> None:
        """Compute and apply the AI move."""
        if self.game_over:
            return

        index = get_best_ai_move(self.board)
        if index != -1:
            self.make_move(index, PLAYER_AI)

        if not self.handle_game_end():
            self.status_label.config(text="Your turn (X).")

    def make_move(self, index: int, player: str) -> None:
        """Apply a move to board and update the matching button."""
        self.board[index] = player
        self.buttons[index].config(text=player, state=tk.DISABLED)

    def handle_game_end(self) -> bool:
        """Check winner/draw and show replay dialog when round ends."""
        winner = check_winner(self.board)
        if winner == PLAYER_HUMAN:
            self.finish_game("You win! Great move.")
            return True
        if winner == PLAYER_AI:
            self.finish_game("AI wins. Try again!")
            return True
        if is_draw(self.board):
            self.finish_game("It's a draw.")
            return True
        return False

    def finish_game(self, message: str) -> None:
        """Set final state and ask user whether to replay."""
        self.game_over = True
        self.status_label.config(text=message)

        play_again = messagebox.askyesno("Game Over", f"{message}\n\nPlay again?")
        if play_again:
            self.reset_game()

    def reset_game(self) -> None:
        """Reset board state and UI for a new round."""
        self.board = create_board()
        self.game_over = False
        self.status_label.config(text="Your turn (X). Click a position (1-9).")

        for index, button in enumerate(self.buttons):
            button.config(text=str(index + 1), state=tk.NORMAL)


def main() -> None:
    """Application entry point."""
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
