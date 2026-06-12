# Created with the help of Gemini (AI) from Google

import tkinter as tk
from tkinter import messagebox
import random

# Programming Terminology DB (6-Letter Words with Educational Definitions)
DB_PROGRAMMING_TERMS = {
    "ARRAYS": "Linear data structures that store elements of the same data type at contiguous memory locations.",
    "STRING": "A sequence of characters, either as a literal constant or as some kind of variable, treated as a primitive.",
    "OBJECT": "An instance of a class in object-oriented programming that contains both state and behavior.",
    "THROWS": "A keyword used in method signatures to declare that the method might pass an exception upwards.",
    "DOCKER": "A platform designed to help developers build, share, and run modern applications using containerization.",
    "RETURN": "A statement that terminates the execution of a function and passes a value back to the caller.",
    "COMMIT": "An operation that saves a set of local source code changes permanently into a version control repository.",
    "SOURCE": "The human-readable set of instructions written by a programmer that defines how a piece of software works.",
    "PYTHON": "An interpreted, high-level, general-purpose programming language known for its code readability.",
    "METHOD": "A function that belongs to a class or an object instance and operates on its encapsulated data."
}

class WordGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Guessing Game - v2.0")
        
        # Improvement 1: Setup explicit layout parameters to ensure all elements fit comfortably
        self.root.geometry("500x750")
        self.root.configure(bg="#f0f0f0")
        
        # Improvement 2: Keyboard Accessibility Binding
        self.root.bind('<Return>', self.check_guess)
        
        self.word_length = 6
        self.max_guesses = 6
        
        self.setup_ui()
        self.start_new_game()

    def setup_ui(self):
        # Header text
        self.title_label = tk.Label(self.root, text="Word Guessing Game", font=("Helvetica", 24, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=20)

        # Create a frame for the 6x6 grid
        self.grid_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.grid_frame.pack(padx=20, pady=10)
        
        self.labels = []
        # Populate the 6x6 grid with optimized sizing parameters (V2 Adjustment)
        for row in range(self.max_guesses):
            row_labels = []
            for col in range(self.word_length):
                lbl = tk.Label(
                    self.grid_frame, 
                    text="", 
                    width=2, 
                    height=1, 
                    font=("Helvetica", 20, "bold"),
                    bg="lightgrey",
                    fg="black",
                    relief="groove"
                )
                lbl.grid(row=row, column=col, padx=5, pady=5)
                row_labels.append(lbl)
            self.labels.append(row_labels)
            
        self.entry_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.entry_frame.pack(pady=15)
        
        self.guess_entry = tk.Entry(self.entry_frame, font=("Helvetica", 18), width=15)
        self.guess_entry.pack(side=tk.LEFT, padx=10)
        
        self.submit_btn = tk.Button(
            self.entry_frame, 
            text="Submit Guess", 
            font=("Helvetica", 14), 
            command=self.check_guess
        )
        self.submit_btn.pack(side=tk.LEFT)

        # Improvement 3: Active Programming Definition / Hint Box at the bottom of the UI
        self.hint_title = tk.Label(
            self.root, 
            text="[ Programming Definition Hint ]", 
            font=("Helvetica", 11, "bold"), 
            bg="#f0f0f0", 
            fg="#555555"
        )
        self.hint_title.pack(pady=(15, 2))

        self.info_label = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 11, "italic"),
            bg="#e8e8e8", # Highlight block background for clean contrast
            fg="#222222",
            padx=10,
            pady=10,
            wraplength=420,
            justify="center",
            relief="sunken",
            bd=1
        )
        self.info_label.pack(pady=5)

        # Hidden Play Again Button - Appears strictly when game loops terminate
        self.play_again_btn = tk.Button(
            self.root,
            text="Play Again",
            font=("Helvetica", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            command=self.start_new_game
        )

    def start_new_game(self):
        # Select target keyword and pull its definition immediately to supply the gameplay hint
        self.target_word = random.choice(list(DB_PROGRAMMING_TERMS.keys())).upper()
        self.current_guess_row = 0
        
        # Display the active educational definition string straight away
        definition = DB_PROGRAMMING_TERMS.get(self.target_word, "No documentation available.")
        self.info_label.config(text=definition)
        
        # Hide the replay option button from sight during active gameplay rows
        self.play_again_btn.pack_forget()
        
        # Reset the 6x6 grid labels back to native empty defaults
        for row in range(self.max_guesses):
            for col in range(self.word_length):
                self.labels[row][col].config(text="", bg="lightgrey", fg="black")
        
        # Re-verify and clear active state conditions
        self.guess_entry.config(state=tk.NORMAL)
        self.submit_btn.config(state=tk.NORMAL)
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus_set()

    def check_guess(self, event=None):
        if self.current_guess_row >= self.max_guesses:
            return
            
        guess = self.guess_entry.get().strip().upper()
        
        # Strict Input Validation Guard Clauses (prevents software crashes)
        if len(guess) != self.word_length:
            messagebox.showwarning("Invalid Input", f"Your guess must be exactly {self.word_length} letters.")
            return
            
        if not guess.isalpha():
            messagebox.showwarning("Invalid Input", "Your guess must only contain alphabetical letters.")
            return
            
        # Character frequency parsing
        target_letter_counts = {}
        for char in self.target_word:
            target_letter_counts[char] = target_letter_counts.get(char, 0) + 1
            
        colors = ["lightgrey"] * self.word_length
        
        # FIRST PASS: Direct Index Matches (Green)
        for i in range(self.word_length):
            if guess[i] == self.target_word[i]:
                colors[i] = "green"
                target_letter_counts[guess[i]] -= 1
                
        # SECOND PASS: Character exists but misplaced (Blue)
        for i in range(self.word_length):
            if colors[i] == "green":
                continue
            if guess[i] in target_letter_counts and target_letter_counts[guess[i]] > 0:
                colors[i] = "blue"
                target_letter_counts[guess[i]] -= 1

        # Paint results cleanly onto current grid coordinates
        for i in range(self.word_length):
            self.labels[self.current_guess_row][i].config(
                text=guess[i], 
                bg=colors[i], 
                fg="white"
            )
            
        self.current_guess_row += 1
        self.guess_entry.delete(0, tk.END)
        
        # Evaluate End-of-Game triggers
        if guess == self.target_word:
            messagebox.showinfo("Victory", "Congratulations! You guessed the word!")
            self.end_game()
        elif self.current_guess_row >= self.max_guesses:
            messagebox.showinfo("Game Over", f"You ran out of guesses. The word was {self.target_word}.")
            self.end_game()

    def end_game(self):
        # Freeze field entries
        self.guess_entry.config(state=tk.DISABLED)
        self.submit_btn.config(state=tk.DISABLED)
        
        # Append answer reveal directly alongside the active clue panel
        current_hint = DB_PROGRAMMING_TERMS.get(self.target_word)
        self.info_label.config(text=f"ANSWER: {self.target_word}\n\n{current_hint}")
        
        # Insert the hidden action control directly back beneath the panel element
        self.play_again_btn.pack(pady=15)

if __name__ == "__main__":
    root = tk.Tk()
    app = WordGuessingGame(root)
    root.mainloop()