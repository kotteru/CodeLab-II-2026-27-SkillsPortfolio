# CODELAB II ASSESSMENT 01
# Creative Computing Y2 G2 - Miguel Abelardo L Camilo
# MATH QUIZ

import tkinter as tk
import random


#####################
###### STYLING ######
#####################

BG_COLOUR = "#111010"          # dark background
BUTTON_COLOUR = "#1c1f31"      # dark blue-grey buttons
TEXT_COLOUR = "#8fa1ff"        # light purple text
MUTED_COLOUR = "#777777"       # grey text for small labels
FONT_NAME = "Poppins"            # falls back to a default font if not installed

###############################
###### DECLARE VARIABLES ######
###############################

score = 0                        # total score per quiz
attempts = 0                     # attempts per question
question_number = 0              # tracks question user is on
total_questions = 10             # amount of questions per quiz
difficulty = "easy"
num1 = 0                         # first number
num2 = 0                         # second number
op = "+"                         # operation
answer = 0                       # answer to the question
quiz_over = False

###############################
###### DEFINE FUNCTIONS #######
###############################

def switch_to_frame(frame):                                             # switches frame
    frame.tkraise()

def make_button(parent, text, command):                                 # makes a button with the shared styling
    return tk.Button(parent, text=text, command=command,
                     font=(FONT_NAME, 14, "bold"),
                     bg=BUTTON_COLOUR, fg="white",
                     activebackground="#3d566e", activeforeground="white",
                     relief="flat", cursor="hand2")

def rng(difficulty):                                                    # rng stands for random number generator
    if difficulty == "easy":
        return random.randint(1, 9), random.randint(1, 9)               # easy returns single digits
    elif difficulty == "medium":
        return random.randint(10, 99), random.randint(10, 99)           # medium returns double digits
    else:                                                               # else works because only other option provided is hard
        return random.randint(1000, 9999), random.randint(1000, 9999)   # hard returns four digits

def operation():                                                        # returns random operation for each question
    return random.choice(["+", "-"])

def check_guess(guess, answer):
    global attempts                                                     # global makes sure changes to attempts within function apply everywhere
    attempts += 1                                                       # adds attempt every time function is run
    if guess == answer:
        if attempts == 1:                                               # correct answer on first attempt rewards 10 points
            points = 10
        else:
            points = 5                                                  # correct answer on second attempt rewards 5 points
        return True, points                                             # returns boolean and points
    else:
        if attempts >= 2:
            return False, 0                                             # returns 0 points, which skips the question
        return False, None                                              # returns no points, which allows user to try again

def next_question():
    global num1, num2, op, answer, attempts, question_number
    attempts = 0                                                        # resets attempts every question
    question_number += 1                                                # increases question number every time it is called
    num1, num2 = rng(difficulty)
    op = operation()
    if op == "+":
        answer = num1 + num2
    else:
        if num1 < num2:                                                 # makes sure answer is not negative
            num1, num2 = num2, num1
        answer = num1 - num2
    info_label.config(text=f"{difficulty.capitalize()}  |  Question {question_number} of {total_questions}  |  Score: {score}")
    question_label.config(text=f"{num1} {op} {num2} = ?")
    feedback.config(text="Enter your answer above", fg=MUTED_COLOUR)
    entry.delete(0, tk.END)                                             # clear answer box for new question
    entry.focus()                                                       # puts the cursor in the answer box

def start_quiz(chosen):
    global difficulty, score, question_number, quiz_over
    difficulty = chosen                                                 # this difficulty is assigned globally so it can be used in functions like rng
                                                                        # resets score, question number, and quiz_over for new quiz
    score = 0
    question_number = 0
    quiz_over = False
    next_question()                                                     # generate and show first question
    switch_to_frame(quizframe)

def finish():     # ends quiz
    global quiz_over
    quiz_over = True
    final_label.config(text=f"You scored {score} out of {total_questions * 10}")     # displays final score
    if score >= (total_questions * 10) / 2:                                          # pass mark is half of the total points
        message_label.config(text="You passed!")
    else:
        message_label.config(text="Better luck next time!")
    switch_to_frame(resultframe)

def on_submit(event=None):                                                           # event=None lets the Enter key use this function too
    global score
    if quiz_over:
        return
    try:
        guess = int(entry.get())
    except ValueError:
        feedback.config(text="Please type a whole number", fg="red")
        return

    correct, points = check_guess(guess, answer)
    if correct:
        score += points                                                              # increases score by amount of points returned by check_guess function
        if question_number >= total_questions:                                       # compares question number to total questions
            finish()                                                                 # if same, ends quiz
        else:
            next_question()                                                          # if not same, goes next question
    elif points == 0:                                                                # if points return 0, will skip question as there have been 2 attempts
        if question_number >= total_questions:
            finish()
        else:
            next_question()
    else:
        feedback.config(text="Wrong! Try again.", fg="red")                          # lets user know they can try again

############################
###### Create window #######
############################

root = tk.Tk()
root.title("Maths Quiz")
root.geometry("700x600")
root.configure(bg=BG_COLOUR)

# FIRST FRAME (MENU)
startframe = tk.Frame(root, bg=BG_COLOUR)
startframe.place(x=0, y=0, width=700, height=600)

title_label = tk.Label(startframe, text="Simple Math Quiz!!",
                       font=(FONT_NAME, 28, "bold"), bg=BG_COLOUR, fg=TEXT_COLOUR)
title_label.place(x=0, y=60, width=700, height=60)

subtitle_label = tk.Label(startframe, text="Are you smarter than a 5th grader?",
                          font=(FONT_NAME, 13), bg=BG_COLOUR, fg=MUTED_COLOUR)
subtitle_label.place(x=0, y=130, width=700, height=30)

choose_label = tk.Label(startframe, text="Select your difficulty level",
                        font=(FONT_NAME, 16), bg=BG_COLOUR, fg=TEXT_COLOUR)
choose_label.place(x=0, y=210, width=700, height=40)

# buttons run command that starts quiz with chosen difficulty
ezbtn = make_button(startframe, "Easy", lambda: start_quiz("easy"))
ezbtn.place(x=170, y=280, width=360, height=60)

medbtn = make_button(startframe, "Medium", lambda: start_quiz("medium"))
medbtn.place(x=170, y=360, width=360, height=60)

hardbtn = make_button(startframe, "Hard", lambda: start_quiz("hard"))
hardbtn.place(x=170, y=440, width=360, height=60)

# QUIZ FRAME
quizframe = tk.Frame(root, bg=BG_COLOUR)
quizframe.place(x=0, y=0, width=700, height=600)

info_label = tk.Label(quizframe, text="", font=(FONT_NAME, 12), bg=BG_COLOUR, fg=MUTED_COLOUR)
info_label.place(x=0, y=50, width=700, height=30)

question_label = tk.Label(quizframe, text="", font=(FONT_NAME, 36, "bold"), bg=BG_COLOUR, fg=TEXT_COLOUR)
question_label.place(x=0, y=120, width=700, height=80)

entry = tk.Entry(quizframe, font=(FONT_NAME, 20), justify="center")
entry.place(x=250, y=240, width=200, height=50)
entry.bind("<Return>", on_submit)     # pressing Enter also submits

feedback = tk.Label(quizframe, text="", font=(FONT_NAME, 13), bg=BG_COLOUR, fg=MUTED_COLOUR)
feedback.place(x=150, y=310, width=400, height=30)

submit_btn = make_button(quizframe, "Submit", on_submit)
submit_btn.place(x=170, y=370, width=360, height=60)

# RESULT FRAME
resultframe = tk.Frame(root, bg=BG_COLOUR)
resultframe.place(x=0, y=0, width=700, height=600)

finished_label = tk.Label(resultframe, text="Quiz Finished",
                          font=(FONT_NAME, 28, "bold"), bg=BG_COLOUR, fg=TEXT_COLOUR)
finished_label.place(x=0, y=100, width=700, height=60)

final_label = tk.Label(resultframe, text="", font=(FONT_NAME, 18), bg=BG_COLOUR, fg=TEXT_COLOUR)
final_label.place(x=0, y=200, width=700, height=40)

message_label = tk.Label(resultframe, text="", font=(FONT_NAME, 14), bg=BG_COLOUR, fg=MUTED_COLOUR)
message_label.place(x=0, y=260, width=700, height=30)

again_btn = make_button(resultframe, "Play Again", lambda: switch_to_frame(startframe))
again_btn.place(x=170, y=340, width=360, height=60)

quit_btn = make_button(resultframe, "Quit", root.destroy)
quit_btn.place(x=170, y=420, width=360, height=60)

# START WITH STARTFRAME
switch_to_frame(startframe)

# RUN GUI WINDOW
root.mainloop()
