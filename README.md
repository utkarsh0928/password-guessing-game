Password Guessing Game Pro

A robust, feature-rich command-line word guessing game written in Python. This project demonstrates persistent state management, file I/O operations, and comprehensive error handling.

Features

3 Difficulty Levels: Easy, Medium, and Hard word banks.

Save & Resume: Game state is saved automatically. You can close the terminal and resume exactly where you left off.

History Tracking: Keeps a log of all wins and attempts in a history file.

Robust Error Handling: Handles corrupted save files, permission errors, and unexpected interruptions gracefully.

Clean UI: Includes a main menu and screen clearing for a better user experience.

How to Run

Ensure you have Python 3.x installed.

Clone this repository.

Run the game:

python game.py


How to Play

Select New Game and choose a difficulty.

Type your guess.

If you get it wrong, you will receive a hint showing which letters match the secret word in the correct position.

Type MENU at any time to save your progress and return to the main screen.

Project Structure

game.py: The main source code.

game_save.json: (Generated) Stores the active game state.

game_history.txt: (Generated) Stores the history of past wins.
