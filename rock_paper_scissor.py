import tkinter as tk
from random import choice

class RockPaperScissor:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Rock Paper Scissor")
        self.window.geometry("300x200")
        self.player_score = 0
        self.computer_score = 0
        self.create_widgets()

    def create_widgets(self):
        self.player_score_label = tk.Label(self.window, text="Player Score: 0")
        self.player_score_label.pack()
        self.computer_score_label = tk.Label(self.window, text="Computer Score: 0")
        self.computer_score_label.pack()
        self.result_label = tk.Label(self.window, text="")
        self.result_label.pack()
        self.rock_button = tk.Button(self.window, text="Rock", command=self.rock)
        self.rock_button.pack()
        self.paper_button = tk.Button(self.window, text="Paper", command=self.paper)
        self.paper_button.pack()
        self.scissor_button = tk.Button(self.window, text="Scissor", command=self.scissor)
        self.scissor_button.pack()
        self.reset_button = tk.Button(self.window, text="Reset", command=self.reset)
        self.reset_button.pack()

    def computer_choice(self):
        return choice(["rock", "paper", "scissor"])

    def rock(self):
        computer = self.computer_choice()
        if computer == "rock":
            self.result_label['text'] = "It's a tie!"
        elif computer == "paper":
            self.computer_score += 1
            self.computer_score_label['text'] = f"Computer Score: {self.computer_score}"
            self.result_label['text'] = "Paper covers rock! Computer wins!"
        else:
            self.player_score += 1
            self.player_score_label['text'] = f"Player Score: {self.player_score}"
            self.result_label['text'] = "Rock smashes scissor! Player wins!"

    def paper(self):
        computer = self.computer_choice()
        if computer == "rock":
            self.player_score += 1
            self.player_score_label['text'] = f"Player Score: {self.player_score}"
            self.result_label['text'] = "Paper covers rock! Player wins!"
        elif computer == "paper":
            self.result_label['text'] = "It's a tie!"
        else:
            self.computer_score += 1
            self.computer_score_label['text'] = f"Computer Score: {self.computer_score}"
            self.result_label['text'] = "Scissor cuts paper! Computer wins!"

    def scissor(self):
        computer = self.computer_choice()
        if computer == "rock":
            self.computer_score += 1
            self.computer_score_label['text'] = f"Computer Score: {self.computer_score}"
            self.result_label['text'] = "Rock smashes scissor! Computer wins!"
        elif computer == "paper":
            self.player_score += 1
            self.player_score_label['text'] = f"Player Score: {self.player_score}"
            self.result_label['text'] = "Scissor cuts paper! Player wins!"
        else:
            self.result_label['text'] = "It's a tie!"

    def reset(self):
        self.player_score = 0
        self.computer_score = 0
        self.player_score_label['text'] = "Player Score: 0"
        self.computer_score_label['text'] = "Computer Score: 0"
        self.result_label['text'] = ""

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    game = RockPaperScissor()
    game.run()