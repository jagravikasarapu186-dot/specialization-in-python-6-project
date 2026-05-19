import random
from tkinter import *
from tkinter import messagebox

# Setting up Game Window
game_win = Tk()
game_win.title('Rock Paper Scissors Game')
game_win.geometry('500x450')
game_win.configure(bg='#2c3e50')

# Application variables
user_score = 0
comp_score = 0
choices = ["Rock", "Paper", "Scissors"]

# Main Game logic
def play_game(user_choice):
    global user_score, comp_score
    comp_choice = random.choice(choices)
    
    # Update choice labels
    user_choice_lbl.config(text=f"Your Choice: {user_choice}", fg="#ecf0f1")
    comp_choice_lbl.config(text=f"Computer's Choice: {comp_choice}", fg="#ecf0f1")
    
    # Check conditional outcomes
    if user_choice == comp_choice:
        result_lbl.config(text="It's a Tie!", fg="#f1c40f")
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result_lbl.config(text="You Win This Round! 🎉", fg="#2ecc71")
        user_score += 1
    else:
        result_lbl.config(text="Computer Wins This Round! 😢", fg="#e74c3c")
        comp_score += 1
        
    # Update dynamic scores
    score_lbl.config(text=f"Score -> You: {user_score} | Computer: {comp_score}")

def reset_game():
    global user_score, comp_score
    user_score = 0
    comp_score = 0
    score_lbl.config(text="Score -> You: 0 | Computer: 0")
    user_choice_lbl.config(text="Your Choice: None", fg="grey")
    comp_choice_lbl.config(text="Computer's Choice: None", fg="grey")
    result_lbl.config(text="Make your move!", fg="#3498db")

# Title Widget
title_lbl = Label(game_win, text="Rock, Paper, Scissors", font=('Helvetica', 18, 'bold'), bg='#2c3e50', fg='#e67e22')
title_lbl.pack(pady=15)

# Selection Instruction
inst_lbl = Label(game_win, text="Select your option:", font=('Helvetica', 12), bg='#2c3e50', fg='#ecf0f1')
inst_lbl.pack(pady=5)

# Container frame for buttons
btn_frame = Frame(game_win, bg='#2c3e50')
btn_frame.pack(pady=10)

# Creating choice buttons with loop configuration
for index, choice in enumerate(choices):
    btn = Button(btn_frame, text=choice, width=10, font=('Helvetica', 11, 'bold'),
                 bg='#34495e', fg='white', activebackground='#16a085',
                 command=lambda c=choice: play_game(c))
    btn.grid(row=0, column=index, padx=10)

# Separator Line
Frame(game_win, height=2, bd=1, relief=SUNKEN, bg='#7f8c8d').pack(fill=X, padx=50, pady=15)

# Display Arena Info
user_choice_lbl = Label(game_win, text="Your Choice: None", font=('Helvetica', 11), bg='#2c3e50', fg='grey')
user_choice_lbl.pack()

comp_choice_lbl = Label(game_win, text="Computer's Choice: None", font=('Helvetica', 11), bg='#2c3e50', fg='grey')
comp_choice_lbl.pack(pady=5)

# Interactive match results text
result_lbl = Label(game_win, text="Make your move!", font=('Helvetica', 14, 'bold'), bg='#2c3e50', fg='#3498db')
result_lbl.pack(pady=15)

# Active Scoring display board
score_lbl = Label(game_win, text="Score -> You: 0 | Computer: 0", font=('Helvetica', 12, 'bold'), bg='#2c3e50', fg='#ecf0f1')
score_lbl.pack()

# Bottom Control Reset Button
reset_btn = Button(game_win, text="Reset Game", command=reset_game, bg='#95a5a6', fg='black', font=('Helvetica', 9, 'bold'))
reset_btn.pack(side=BOTTOM, pady=20)

game_win.mainloop()