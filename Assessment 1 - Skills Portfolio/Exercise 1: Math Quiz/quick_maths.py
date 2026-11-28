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

tbd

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
