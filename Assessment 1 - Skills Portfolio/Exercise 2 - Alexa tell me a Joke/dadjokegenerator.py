
# CODELAB II ASSESSMENT 01
# Creative Computing Y2 G2 - Miguel Abelardo L Camilo
# Exercise 2:Alexa Tell me a Joke

import random
import tkinter as tk
from tkinter import messagebox

###############################
###### DECLARE VARIABLES ######
###############################

JOKE_FILE = "randomJokes.txt"
jokes = []             # all jokes from the file, each one is [setup, punchline]
remaining = []         # remaining jokes that haven't been told yet
current_joke = None    # the joke alexa is currently telling.


#####################
###### STYLING ######
#####################
window_bg = "#1f2933"
chat_bg = "#f0f4f8"
alexa_bubble = "#bde0fe"
user_bubble = "#d8f3dc"
button_bg = "#00a8e8"
button_hover = "#007ea7"
quit_bg = "#c1121f"


###############################
###### DEFINE FUNCTIONS #######
###############################

def load_jokes():                                                                   # reads the list of jokes from the .txt file and returns a list of [setup, punchline]
    joke_list = []
    try:
        with open(JOKE_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if "?" in line:
                    parts = line.split("?", 1)                                      # split on the first question mark only, in case the punchline has a question mark in it
                    setup = parts[0].strip() + "?"
                    punchline = parts[1].strip()
                    if punchline != "":
                        joke_list.append([setup, punchline])
    except FileNotFoundError:
        messagebox.showerror("File missing",
                             "Put " + JOKE_FILE + " in the same folder as this program.")
    return joke_list


def pick_joke():                                                                    # picks a random joke without repeating until all have been told
    global remaining
    if len(remaining) == 0:
        remaining = list(jokes)
        random.shuffle(remaining)
    return remaining.pop()


def say(speaker, message):                                                          # adds a message to the chat window
    chat.config(state="normal")
    chat.insert("end", speaker + "\n", "name")
    chat.insert("end", message + "\n\n", speaker)
    chat.config(state="disabled")
    chat.see("end")                                                                 # scrolls down to the newest message


def show_setup():                                                                   # Alexa says the setup, then the buttons unlock
    say("Alexa", current_joke[0])
    joke_btn.config(state="normal")
    punch_btn.config(state="normal")
    next_btn.config(state="normal")


def show_punchline():                                                               # Alexa says the punchline
    say("Alexa", current_joke[1])


def tell_new_joke(user_message):
    global current_joke                                                             # sets the current joke to a new one, then shows the setup after a short delay, global so it can be used in show_punchline
    say("You", user_message)
    current_joke = pick_joke()
    joke_btn.config(state="disabled")                                               # lock the buttons until Alexa has finished "speaking"
    punch_btn.config(state="disabled")                                              # ^^^
    next_btn.config(state="disabled")                                               # ^^^
    root.after(600, show_setup)                                                     # waits 600ms, then runs show_setup


def ask_for_punchline():
    if current_joke is None:
        return
    say("You", "What's the punchline?")
    punch_btn.config(state="disabled")
    root.after(600, show_punchline)


def quit_app():
    if messagebox.askyesno("Quit", "Do you want to stop talking to Alexa?"):
        root.destroy()


############################
###### Create window #######
############################

root = tk.Tk()
root.title("Alexa Tell Me A Joke")
root.geometry("620x560")
root.minsize(500, 450)
root.config(bg=window_bg)

title_label = tk.Label(root, text="Alexa", font=("Arial", 22, "bold"),
                       bg=window_bg, fg="white")
title_label.pack(pady=(15, 5))

# chat area: a Text widget with a scrollbar
chat_frame = tk.Frame(root, bg=window_bg)
chat_frame.pack(padx=20, pady=10, fill="both", expand=True)

scrollbar = tk.Scrollbar(chat_frame)
scrollbar.pack(side="right", fill="y")

chat = tk.Text(chat_frame, bg=chat_bg, font=("Arial", 13), wrap="word",
               state="disabled", padx=10, pady=10, yscrollcommand=scrollbar.set)
chat.pack(side="left", fill="both", expand=True)
scrollbar.config(command=chat.yview)

# tags style each speaker's messages differently
chat.tag_config("Alexa", background=alexa_bubble, justify="left",
                lmargin1=10, lmargin2=10, rmargin=80, spacing1=6, spacing3=6)
chat.tag_config("You", background=user_bubble, justify="right",
                lmargin1=80, lmargin2=80, rmargin=10, spacing1=6, spacing3=6)
chat.tag_config("name", font=("Arial", 9, "bold"))

######################
###### BUTTONS #######
######################

button_row = tk.Frame(root, bg=window_bg)
button_row.pack(pady=(5, 20))

joke_btn = tk.Button(button_row, text="Alexa tell me a Joke", width=20,
                     font=("Arial", 11, "bold"), bg=button_bg, fg="white",
                     activebackground=button_hover, activeforeground="white",
                     disabledforeground="#9fb3c8", relief="flat", pady=5,
                     command=lambda: tell_new_joke("Alexa, tell me a joke."))
joke_btn.grid(row=0, column=0, padx=5, pady=5)

punch_btn = tk.Button(button_row, text="Show Punchline", width=15,
                      font=("Arial", 11, "bold"), bg=button_bg, fg="white",
                      activebackground=button_hover, activeforeground="white",
                      disabledforeground="#9fb3c8", relief="flat", pady=5,
                      command=ask_for_punchline)
punch_btn.grid(row=0, column=1, padx=5, pady=5)

next_btn = tk.Button(button_row, text="Next Joke", width=12,
                     font=("Arial", 11, "bold"), bg=button_bg, fg="white",
                     activebackground=button_hover, activeforeground="white",
                     disabledforeground="#9fb3c8", relief="flat", pady=5,
                     command=lambda: tell_new_joke("Another one, please!"))
next_btn.grid(row=1, column=0, padx=5, pady=5, sticky="e")

quit_btn = tk.Button(button_row, text="Quit", width=12,
                     font=("Arial", 11, "bold"), bg=quit_bg, fg="white",
                     activebackground=button_hover, activeforeground="white",
                     relief="flat", pady=5, command=quit_app)
quit_btn.grid(row=1, column=1, padx=5, pady=5, sticky="w")


punch_btn.config(state="disabled")                                                   # nothing to reveal or skip until a joke has been told
next_btn.config(state="disabled")

jokes = load_jokes()                                                                 # load the jokes and start the chat
if len(jokes) > 0:
    say("Alexa", "Hi! Press the blue button and I'll tell you a joke.")
else:
    say("Alexa", "Sorry, I couldn't find any jokes.")
    joke_btn.config(state="disabled")

# run window
root.mainloop()
