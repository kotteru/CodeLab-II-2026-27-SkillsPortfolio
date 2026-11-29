# CODELAB II ASSESSMENT 01                                                              
#           ...       ....
#        ...   ..   ..    ...
#       .        . .  o      .
#      .          v           .
#      . o       ___     o    .
#      .     _---   -_      .
#     o .   /^        '\     .
#        . /   _- /|.  |  o
#          |f1/0   @\Y?u\
#      o   /u'\_ v _/ f:j|    o
#         /!#%|'-_- '\%k*|
#     o   |*@/        \_/
#         \)&|           
#
# Creative Computing Y2 G2 - Miguel Abelardo L Camilo
# Exercise 1: Math Quiz

import tkinter as tk
import random                     # used to make the random numbers and random operations
import tkinter.font as tkfont     # I need this to check if the Poppins font is installed
# REFERENCE FOR IMPORTING tkinter.font SO I CAN CHECK WHICH FONTS ARE INSTALLED
# Python Software Foundation (2026). tkinter - Python interface to Tcl/Tk. [online] Python documentation.
# Available at: https://docs.python.org/3/library/tkinter.html [Accessed 24 Nov. 2026].

#####################
###### STYLING ######
#####################

BG = "#111111"          # main dark background
ACCENT = "#8c9eff"      # blue/purple used for the title and headings
GREY = "#808080"        # tagline and small text
BTN = "#1b1f33"         # dark navy buttons
BTN_HOVER = "#262c4a"   # slightly lighter navy when the mouse is over a button

###############################
###### DECLARE VARIABLES ######
###############################

score = 0                # how many questions the user got right in this quiz
question_number = 0      # keeps track of which question the user is on
total_questions = 10     # amount of questions per quiz, I can change this one number to make the quiz longer or shorter
correct_answer = 0       # the answer to the current question, function "check_answer" compares the user's guess to this
max_number = 10          # this changes depending on the difficulty picked

###############################
###### DEFINE FUNCTIONS #######
###############################

# ---------- HIGH SCORE FILE ---------- #
def load_high_score():                                          # gets the saved high score from the text file
    # the file won't exist the first time the game is played so I use try/except
    try:
        file = open("highscore.txt", "r")                       # "r" means read only
        best = int(file.read())                                 # the file only holds text so I turn it into a number
        file.close()                                            # close the file when I'm finished with it
        return best
    except FileNotFoundError:
        return 0                                                # no file yet so the high score starts at 0
    except ValueError:
        # in case someone messes with the file and it isn't a number
        return 0


def save_high_score(new_score):                                 # saves a new high score into the text file
    file = open("highscore.txt", "w")                           # "w" creates the file if it's missing and replaces what was in it
    file.write(str(new_score))                                  # write() only accepts text so I use str() on the number
    file.close()


# ---------- SCREEN SWITCHING ---------- #
def show_frame(frame):                                          # switches to the frame (screen) I give it
    # hide all three screens then show the one we want
    menu_frame.pack_forget()                                    # pack_forget() hides a frame without deleting it
    quiz_frame.pack_forget()
    result_frame.pack_forget()
    frame.pack(fill="both", expand=True)                        # fill and expand make the frame cover the whole window


# ---------- QUIZ FUNCTIONS ---------- #
def start_quiz(difficulty_number):
    # runs when one of the difficulty buttons is clicked
    global score, question_number, max_number                   # global makes sure the changes apply outside of this function too
    max_number = difficulty_number                              # the biggest number a question can use (10, 20 or 50)
    # resets the score and question number so a new quiz doesn't carry over the old one
    score = 0
    question_number = 0
    score_label.config(text="Score: 0")                         # config() changes the text on a label that already exists
    show_frame(quiz_frame)                                      # moves from the menu to the quiz screen
    next_question()                                             # generate and show the first question


def next_question():
    global question_number, correct_answer

    # if all the questions have been asked then the quiz is over
    if question_number == total_questions:
        finish_quiz()
        return                                                  # return stops the function so it doesn't make an 11th question

    question_number += 1                                        # adds 1 every time a new question is made

    num1 = random.randint(1, max_number)                        # randint picks a whole number between 1 and max_number
    num2 = random.randint(1, max_number)
    symbol = random.choice(["+", "-", "x"])                     # picks one of the three operations at random

    # works out the answer depending on which operation was picked
    if symbol == "+":
        correct_answer = num1 + num2
    elif symbol == "-":
        # swap the numbers if needed so the answer is never negative
        if num1 < num2:
            num1, num2 = num2, num1                             # swaps the two numbers in one line
        correct_answer = num1 - num2
    else:                                                       # else works because the only option left is "x"
        correct_answer = num1 * num2                            # I use * for the maths but show "x" on screen because it looks better

    # f-strings let me put the variables straight into the text
    progress_label.config(text=f"Question {question_number} of {total_questions}")
    question_label.config(text=f"{num1} {symbol} {num2} = ?")

    # clear the box, clear the feedback and turn the button back on
    answer_entry.delete(0, tk.END)                              # clears the answer box from the last question
    feedback_label.config(text="")                              # removes the old Correct/Wrong message
    submit_button.config(state="normal")                        # the button was turned off in check_answer so I turn it back on
    answer_entry.focus()                                        # puts the cursor in the answer box so the user can just type


def check_answer():
    global score

    # if the button is disabled (waiting for next question) ignore the Enter key
    # I added this because pressing Enter twice quickly was skipping questions
    if submit_button["state"] == "disabled":
        return

    # the entry box gives back text so it has to be turned into a number
    # try/except stops the program crashing if the user types letters
    try:
        user_answer = int(answer_entry.get())                   # get() takes whatever the user typed in the box
    except ValueError:
        feedback_label.config(text="Please type a whole number!", fg="orange")
        return                                                  # stops here so the question doesn't get counted

    # compares the guess to the real answer
    if user_answer == correct_answer:
        score += 1                                              # 1 point for every correct answer
        feedback_label.config(text="Correct!", fg="#6fdc8c")    # fg changes the text color, green for correct
    else:
        feedback_label.config(text=f"Wrong! The answer was {correct_answer}", fg="#ff6b6b")   # red for wrong, also shows the answer

    score_label.config(text=f"Score: {score}")                  # updates the score on screen
    submit_button.config(state="disabled")                      # turns the button off so the user can't answer the same question twice

    # wait 1 second (1000 milliseconds) then show the next question
    # I used after() instead of time.sleep() because sleep would freeze the whole window
    root.after(1000, next_question)


def finish_quiz():                                              # runs after the last question is answered
    best = load_high_score()                                    # gets the saved high score so I can compare it

    result_score_label.config(text=f"You scored {score} out of {total_questions}")

    # checks if the user beat the saved high score
    if score > best:
        result_best_label.config(text="NEW HIGH SCORE!", fg="#6fdc8c")
        save_high_score(score)                                  # only saves when it's a new record
    else:
        result_best_label.config(text=f"The high score is {best}", fg=GREY)

    # update the high score shown on the menu too
    best_label.config(text=f"High score: {load_high_score()}")
    show_frame(result_frame)                                    # moves to the results screen


def make_button(parent, text, command):
    # one function to make all the buttons so they look the same
    # this saves me from copy and pasting the same styling for every button
    button = tk.Button(parent, text=text, command=command,
                       font=(FONT, 13, "bold"), bg=BTN, fg="white",
                       activebackground=BTN_HOVER, activeforeground="white",     # the colors while the button is being clicked
                       relief="flat", bd=0, cursor="hand2")                      # flat and no border for the modern look, hand2 gives the pointer cursor
    # change the color when the mouse goes over the button
    # the lambda has "event" because bind() always sends an event to the function
    button.bind("<Enter>", lambda event: button.config(bg=BTN_HOVER))            # mouse moves onto the button
    button.bind("<Leave>", lambda event: button.config(bg=BTN))                  # mouse moves off the button
    return button                                               # sends the finished button back so I can use .pack() on it

############################
###### Create window #######
############################

root = tk.Tk()                                                  # makes the main window
root.title("Simple Math Quiz!!")                                # text shown at the top of the window
root.geometry("700x600")                                        # width x height in pixels, same size as the design
root.config(bg=BG)
root.resizable(False, False)                                    # stops the user from resizing so the layout doesn't break
root.iconbitmap('Exercise 1 - Math Quiz\\mathquiz.ico')         # sets the window icon to a purple lucky block icon

# this program uses the Poppins font from google fonts if a computer doesn't have it installed falls back to Arial
# so I check the list of fonts and use Arial if it's missing
# this has to be after tk.Tk() because tkfont.families() needs the window to exist first
if "Poppins" in tkfont.families():
    FONT = "Poppins"
else:
    FONT = "Arial"

# ---------- MENU SCREEN ---------- #
menu_frame = tk.Frame(root, bg=BG)                              # each screen is its own frame so I can show and hide them

title_label = tk.Label(menu_frame, text="Simple Math Quiz!!", font=(FONT, 28, "bold"),
                       bg=BG, fg=ACCENT)
title_label.pack(pady=(60, 5))                                  # pady=(top, bottom) is the space above and below the widget

tagline_label = tk.Label(menu_frame, text="Are you smarter than a 5th grader?",
                         font=(FONT, 12), bg=BG, fg=GREY)
tagline_label.pack()

pick_label = tk.Label(menu_frame, text="Select your difficulty level",
                      font=(FONT, 15), bg=BG, fg=ACCENT)
pick_label.pack(pady=(50, 25))

# buttons run a command that starts the quiz with the chosen difficulty
# lambda lets me give start_quiz a number, without it the function would run straight away when the program starts
# padx=170 leaves a 360px wide button in the middle of the 700px window
easy_button = make_button(menu_frame, "Easy", lambda: start_quiz(10))           # easy uses numbers 1-10
easy_button.pack(fill="x", padx=170, ipady=16, pady=10)         # ipady makes the button taller from the inside

medium_button = make_button(menu_frame, "Medium", lambda: start_quiz(20))       # medium uses numbers 1-20
medium_button.pack(fill="x", padx=170, ipady=16, pady=10)

hard_button = make_button(menu_frame, "Hard", lambda: start_quiz(50))           # hard uses numbers 1-50
hard_button.pack(fill="x", padx=170, ipady=16, pady=10)

# shows the saved high score when the program first opens
best_label = tk.Label(menu_frame, text=f"High score: {load_high_score()}",
                      font=(FONT, 10), bg=BG, fg=GREY)
best_label.pack(pady=15)


# ---------- QUIZ SCREEN ---------- #
quiz_frame = tk.Frame(root, bg=BG)

score_label = tk.Label(quiz_frame, text="Score: 0", font=(FONT, 12), bg=BG, fg=GREY)
score_label.pack(pady=(30, 0))

progress_label = tk.Label(quiz_frame, text="", font=(FONT, 12), bg=BG, fg=ACCENT)           # text is empty for now, next_question fills it in
progress_label.pack(pady=(50, 10))

question_label = tk.Label(quiz_frame, text="", font=(FONT, 36, "bold"), bg=BG, fg="white")  # the big maths question in the middle
question_label.pack(pady=20)

# the answer box, I styled it to match the buttons
# insertbackground is the color of the blinking cursor, without it the cursor is black and can't be seen on the dark background
answer_entry = tk.Entry(quiz_frame, font=(FONT, 18), width=10, justify="center",
                        bg=BTN, fg="white", insertbackground="white",
                        relief="flat", highlightthickness=0)
answer_entry.pack(ipady=10, pady=20)

submit_button = make_button(quiz_frame, "Submit", check_answer)                              # no lambda needed here because there's nothing to give the function
submit_button.pack(fill="x", padx=250, ipady=12, pady=10)

feedback_label = tk.Label(quiz_frame, text="", font=(FONT, 13), bg=BG, fg="white")           # shows Correct / Wrong messages
feedback_label.pack(pady=15)


# ---------- RESULTS SCREEN ---------- #
result_frame = tk.Frame(root, bg=BG)

result_title_label = tk.Label(result_frame, text="Quiz Finished!", font=(FONT, 28, "bold"),
                              bg=BG, fg=ACCENT)
result_title_label.pack(pady=(100, 20))

result_score_label = tk.Label(result_frame, text="", font=(FONT, 18), bg=BG, fg="white")     # finish_quiz fills this in with the score
result_score_label.pack(pady=10)

result_best_label = tk.Label(result_frame, text="", font=(FONT, 13), bg=BG, fg=GREY)         # finish_quiz fills this in with the high score message
result_best_label.pack(pady=10)

# Play Again goes back to the menu so the user can pick a difficulty again
play_again_button = make_button(result_frame, "Play Again", lambda: show_frame(menu_frame))
play_again_button.pack(fill="x", padx=170, ipady=16, pady=(50, 10))


# pressing Enter does the same as clicking Submit
# bind sends an event so I use lambda to ignore it and call check_answer
root.bind("<Return>", lambda event: check_answer())

# start on the menu screen
show_frame(menu_frame)

# RUN GUI WINDOW
# mainloop keeps the window open and listening for clicks and key presses
root.mainloop()
