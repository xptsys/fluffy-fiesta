Word Guessing Game - Sprint 1
=============================

Description:
------------
This is the Sprint 1 release of the Word Guessing Game. It is a desktop application built using Python's built-in GUI library, Tkinter. The game challenges you to guess a 6-letter target word ("PYTHON") within 6 attempts. 

The game provides visual feedback for each guess:
- Green: The letter is in the word and in the correct position.
- Blue: The letter is in the word but in the wrong position.
- Light Grey: The letter is not in the target word.

Prerequisites:
--------------
- Python 3.x must be installed on your system. 
- Tkinter is required (this is included by default with standard Python installations on Windows, but may require a separate package install on some Linux distributions, e.g., `sudo apt-get install python3-tk` on Linux Mint/Ubuntu).

How to Run the Application:
---------------------------
1. Save the provided Python code into a file named `word_game.py` (or similar).
2. Open your terminal (Linux/macOS) or Command Prompt / PowerShell (Windows).
3. Navigate to the directory where you saved the file using the `cd` command.
   Example: `cd path/to/your/folder`
4. Run the script using the Python interpreter:
   - On Windows: `python word_game.py`
   - On macOS/Linux: `python3 word_game.py`

How to Play:
------------
1. Once the application window opens, click on the text entry box at the bottom.
2. Type your 6-letter guess.
3. Press the "Enter" key on your keyboard or click the "Submit Guess" button.
4. The grid will update with your guess and the corresponding colors.
5. Continue guessing until you find the word or run out of your 6 attempts!

Notes for Developers:
---------------------
- The target word is currently hardcoded to "PYTHON" for Sprint 1. 
- The application includes a two-pass checking algorithm to accurately handle duplicate letters in user guesses.