# Tic-Tac-Toe AI (Task 1)

## Project Overview

This project is a GUI-based Tic-Tac-Toe game built for the CodSoft AI Internship.
A human player competes against an AI opponent that uses the Minimax algorithm to make optimal decisions.

## Features

- Human vs AI gameplay with a desktop GUI (Tkinter)
- AI powered by Minimax for optimal play
- Position-based board using buttons labeled `1` to `9`
- Clear visual board updates after every move
- Click-safe input handling (occupied cells cannot be selected)
- Automatic winner and draw detection
- Replay option via pop-up prompt + New Game button
- Beginner-friendly and modular function-based code

## Concepts Used

- Game state representation
- Turn-based game loop
- Input validation
- Win/draw condition checks
- Minimax algorithm (decision tree search)
- Recursion and backtracking

## Tech Stack

- Python 3.10+
- Tkinter (Python Standard Library, no external packages)

## How to Run

1. Move into this folder:

   ```bash
   cd tic-tac-toe
   ```

2. Run the game:

   ```bash
   python main.py
   ```

3. Interact with the GUI:

- Click any available cell (`1` to `9`) to place `X`.
- The AI places `O` automatically after your turn.

## Example Gameplay (Description)

- The board opens with buttons labeled `1` to `9`.
- You click an available position to place your mark (`X`).
- The AI immediately responds with its best possible move (`O`).
- The board updates after each turn until a winner is found or the match ends in a draw.
- A replay prompt appears when the game ends, and a **New Game** button is also available.

## Why Minimax Is Used

Minimax evaluates all possible future game states and selects the move that maximizes the AI's outcome while assuming the human plays optimally. In Tic-Tac-Toe, this allows the AI to play perfectly, meaning it will never lose when implemented correctly.

## Future Improvements

- Add difficulty levels (easy, medium, hard)
- Add score tracking across rounds
- Highlight winning combinations visually
- Add optional alpha-beta pruning for efficiency
