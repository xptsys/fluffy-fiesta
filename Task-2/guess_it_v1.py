# Generated with AI assistance
import tkinter as tk
from tkinter import messagebox

class WordGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Guessing Game - Sprint 1")
        self.root.configure(bg="#f0f0f0")
        
        # Game State Variables
        self.target_word = "PYTHON"  # 6-letter word to match the 6x6 grid
        self.word_length = 6
        self.max_guesses = 6
        self.current_guess_row = 0
        
        self.labels = []
        
        self.setup_ui()

    def setup_ui(self):
        # Create a frame for the 6x6 grid
        self.grid_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.grid_frame.pack(padx=20, pady=20)
        
        # Populate the 6x6 grid of Tkinter Label widgets
        for row in range(self.max_guesses):
            row_labels = []
            for col in range(self.word_length):
                lbl = tk.Label(
                    self.grid_frame, 
                    text="", 
                    width=4, 
                    height=2, 
                    font=("Helvetica", 24, "bold"),
                    bg="lightgrey",
                    fg="black",
                    relief="groove"
                )
                lbl.grid(row=row, column=col, padx=5, pady=5)
                row_labels.append(lbl)
            self.labels.append(row_labels)
            
        # Single Entry widget for the entire word (Change from Sprint 0)
        self.entry_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.entry_frame.pack(pady=10)
        
        self.guess_entry = tk.Entry(self.entry_frame, font=("Helvetica", 18), width=15)
        self.guess_entry.pack(side=tk.LEFT, padx=10)
        
        # Bind the Enter key to the guess function for ease of use
        self.guess_entry.bind("<Return>", lambda event: self.check_guess())
        
        self.submit_btn = tk.Button(
            self.entry_frame, 
            text="Submit Guess", 
            font=("Helvetica", 14), 
            command=self.check_guess
        )
        self.submit_btn.pack(side=tk.LEFT)

    def check_guess(self):
        if self.current_guess_row >= self.max_guesses:
            messagebox.showinfo("Game Over", f"No more guesses! The word was {self.target_word}.")
            return
            
        guess = self.guess_entry.get().upper()
        
        # Validation
        if len(guess) != self.word_length:
            messagebox.showwarning("Invalid Input", f"Your guess must be exactly {self.word_length} letters.")
            return
            
        # --- THE TRICKY PART: First Pass and Second Pass Logic ---
        
        # 1. Count occurrences of each letter in the target word
        target_letter_counts = {}
        for char in self.target_word:
            target_letter_counts[char] = target_letter_counts.get(char, 0) + 1
            
        # Array to store the final color for each letter in the guess
        colors = ["lightgrey"] * self.word_length
        
        # FIRST PASS: Check for exact matches (Green)
        for i in range(self.word_length):
            if guess[i] == self.target_word[i]:
                colors[i] = "green"
                # Deduct from the count so we don't double-count duplicates
                target_letter_counts[guess[i]] -= 1
                
        # SECOND PASS: Check for correct letters in the wrong place (Blue)
        for i in range(self.word_length):
            # Skip letters that were already marked green in the first pass
            if colors[i] == "green":
                continue
                
            # If the letter is in the target word and we still have "counts" left for it
            if guess[i] in target_letter_counts and target_letter_counts[guess[i]] > 0:
                colors[i] = "blue"
                target_letter_counts[guess[i]] -= 1

        # --- Update the UI Grid ---
        for i in range(self.word_length):
            self.labels[self.current_guess_row][i].config(
                text=guess[i], 
                bg=colors[i], 
                fg="white"
            )
            
        self.current_guess_row += 1
        self.guess_entry.delete(0, tk.END)
        
        # Win/Loss Conditions
        if guess == self.target_word:
            messagebox.showinfo("Victory", "Congratulations! You guessed the word!")
            self.submit_btn.config(state=tk.DISABLED)
        elif self.current_guess_row >= self.max_guesses:
            messagebox.showinfo("Game Over", f"You ran out of guesses. The word was {self.target_word}.")
            self.submit_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = WordGuessingGame(root)
    root.mainloop()