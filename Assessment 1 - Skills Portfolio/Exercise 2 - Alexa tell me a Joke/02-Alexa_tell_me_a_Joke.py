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
# Exercise 2: Alexa Tell me a Joke

import random
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk                  
# REFERENCE FOR USING Pillow (PIL) TO OPEN A .jpg IMAGE IN TKINTER
# OneUptime (2026). How to Fix Tkinter Image Display Issues. [online] OneUptime.com.
# Available at: https://oneuptime.com/blog/post/2026-01-25-fix-tkinter-image-display-issues/markdown [Accessed 27 Nov. 2026].

###############################
###### DECLARE VARIABLES ######
###############################

JOKE_FILE = "Exercise 2 - Alexa tell me a Joke\\randomJokes.txt"    # the file that contains the jokes
IMAGE_FILE = "Exercise 2 - Alexa tell me a Joke\\wallpaper.jpg"     # the background image
jokes = []                                      # all jokes from the file, each one is [setup, punchline]
remaining = []                                  # remaining jokes that haven't been told yet
current_joke = None                             # the joke alexa is currently telling
bg_raw = None                                   # the original wallpaper, kept so it can be resized again and again

# REFERENCE FOR KEEPING A VARIABLE POINTING AT THE IMAGE (bg_photo)
# Python.org Discussions (n.d.). Tkinter: don't deallocate images that are in use. [online] Discuss.python.org.
# Available at: https://discuss.python.org/t/tkinter-dont-deallocate-images-that-are-in-use/106993 [Accessed 27 Nov. 2026].

bg_photo = None                                 # the resized wallpaper (kept in a variable so tkinter doesn't delete it)
bg_label = None                                 # the label that displays the wallpaper


#####################
###### STYLING ######
#####################

BG_COLOR = "#4a8a8f"           # teal, only shown if the wallpaper can't be found
TITLE_COLOR = "#1f4f57"        # dark teal title bar
FRAME_COLOR = "#d8cba0"        # tan window frame and menu bar
PAGE_COLOR = "#f6efd9"         # cream "paper" inside the window
BUBBLE_COLOR = "#e8dcae"       # speech bubble
BUTTON_COLOR = "#d9cb98"       # tan buttons
BUTTON_HOVER = "#c9ba82"       # darker tan when a button is pressed
TEXT_COLOR = "#222222"         # dark text and outlines
MUTED_COLOR = "#8a8466"        # grey text for disabled buttons
FONT_NAME = "Tahoma"             # retro windows font


###############################
###### DEFINE FUNCTIONS #######
###############################

def load_jokes():                                   # reads the jokes from the .txt file and returns a list of [setup, punchline]
    joke_list = []

    # REFERENCE FOR USING try AND except TO HANDLE A MISSING FILE
    # W3Schools (2026). Python Try Except. [online] W3schools.com.
    # Available at: https://www.w3schools.com/Python/python_try_except.asp [Accessed 27 Nov. 2026].
    try:
        with open(JOKE_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if "?" in line:

    # REFERENCE FOR USING split() WITH maxsplit = 1
    # W3Schools (2026). Python String split() Method. [online] W3schools.com.
    # Available at: https://www.w3schools.com/Python/ref_string_split.asp [Accessed 27 Nov. 2026].
                    parts = line.split("?", 1)      # split on the first question mark only, in case the punchline has one in it
                    setup = parts[0].strip() + "?"
                    punchline = parts[1].strip()
                    if punchline != "":
                        joke_list.append([setup, punchline])
    except FileNotFoundError:
        messagebox.showerror("File missing", "Could not find " + JOKE_FILE)
    return joke_list


def load_background():                              # loads the wallpaper and puts it behind everything else
    global bg_raw, bg_photo, bg_label
    try:
        bg_raw = Image.open(IMAGE_FILE)
        picture = bg_raw.resize((640, 480), Image.BILINEAR)     # starting size matches the default window size
        bg_photo = ImageTk.PhotoImage(picture)
        bg_label = tk.Label(root, image=bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)       # covers the whole window
    except FileNotFoundError:
        messagebox.showerror("Image missing", "Could not find " + IMAGE_FILE)


# REFERENCE FOR RESIZING A BACKGROUND IMAGE WHEN THE WINDOW SIZE CHANGES
# Tutorialspoint (n.d.). How to resize the background image to window size in Tkinter? [online] Tutorialspoint.com.
        # Available at: https://www.tutorialspoint.com/article/how-to-resize-the-background-image-to-window-size-in-tkinter [Accessed 27 Nov. 2026].
# REFERENCE FOR RESIZING FROM A STORED COPY OF THE ORIGINAL IMAGE (bg_raw)
# GeeksforGeeks (2022). How to Dynamically Resize Background Images - Tkinter. [online] GeeksforGeeks.
        # Available at: https://www.geeksforgeeks.org/how-to-dynamically-resize-background-images-tkinter/amp/ [Accessed 27 Nov. 2026].

def resize_background(event):                       # runs every time the window changes size, stretches the wallpaper to fit
    global bg_photo
    if event.widget != root:                        # ignore resize events coming from widgets inside the window
        return
    if bg_raw is None:                              # no wallpaper was loaded, so nothing to resize
        return
    if event.width < 50 or event.height < 50:       # ignore tiny sizes (e.g. when minimised)
        return
    picture = bg_raw.resize((event.width, event.height), Image.BILINEAR)
    bg_photo = ImageTk.PhotoImage(picture)
    bg_label.config(image=bg_photo)


def pick_joke():                                    # picks a random joke without repeating until all have been told

    # REFERENCE FOR USING global TO CHANGE A GLOBAL VARIABLE INSIDE A FUNCTION
    # W3Schools (2026). Python Global Variables. [online] W3schools.com.
            # Available at: https://www.w3schools.com/python/gloss_python_global_variables.asp [Accessed 27 Nov. 2026].
    global remaining
    if len(remaining) == 0:
        remaining = list(jokes)                     # copy, so shuffling doesn't scramble the original list

    # REFERENCE FOR USING shuffle() (CHANGES THE LIST ITSELF, RETURNS NOTHING)
    # W3Schools (2026). Python Random shuffle() Method. [online] W3schools.com.
            # Available at: https://www.w3schools.com/Python/ref_random_shuffle.asp [Accessed 27 Nov. 2026].
        random.shuffle(remaining)

    # REFERENCE FOR USING pop() (REMOVES AND RETURNS THE LAST ITEM)
    # W3Schools (2026). Python List pop() Method. [online] W3schools.com.
            # Available at: https://www.w3schools.com/Python/ref_list_pop.asp [Accessed 27 Nov. 2026].
    return remaining.pop()


def show_setup():                                   # alexa says the setup, then the buttons unlock
    setup_label.config(text=current_joke[0])
    joke_btn.config(state="normal")
    punch_btn.config(state="normal")
    next_btn.config(state="normal")


def tell_new_joke():
    global current_joke                             # global so show_punchline can use the current joke
    current_joke = pick_joke()
    setup_label.config(text="Hmm, let me think...")
    punch_label.config(text="")                     # clear the old punchline
    joke_btn.config(state="disabled")               # lock the buttons until alexa has finished "thinking"
    punch_btn.config(state="disabled")
    next_btn.config(state="disabled")

    # REFERENCE FOR USING after() WITH THE FUNCTION NAME AND NO BRACKETS
    # RichMac (2017). tkinter after method executing immediately. [online] Stack Overflow (mirror copy).
            # Available at: https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/47852221/tkinter-after-method-executing-immediately [Accessed 27 Nov. 2026].
    root.after(600, show_setup)                     # waits 600ms, then runs show_setup


def show_punchline():                               # shows the punchline below the setup
    if current_joke is None:
        return
    punch_label.config(text=current_joke[1])
    punch_btn.config(state="disabled")


# REFERENCE FOR USING destroy() IN COMMAND
# Elance, P. (2026). Destroy() Method in Tkinter - Python. [online] Tutorialspoint.com.
        # Available at: https://www.tutorialspoint.com/article/destroy-method-in-tkinter-python [Accessed 22 Nov. 2026].
def quit_app():
    if messagebox.askyesno("Quit", "Do you want to stop talking to Alexa?"):
        root.destroy()


############################
###### CREATE WINDOW #######
############################

root = tk.Tk()
root.title("Alexa Tell Me A Joke")
root.geometry("640x480")                            # default size only, the window can still be resized
root.minsize(480, 400)                              # smallest size before the layout starts getting cut off
root.config(bg=BG_COLOR)
root.iconbitmap('assessment_01\\clippy.ico')        # sets the window icon to the clippy office assistant

load_background()                                   # must come before the other widgets so they sit on top of the picture
root.bind("<Configure>", resize_background)         # calls resize_background whenever the window size changes

# the retro window
window_frame = tk.Frame(root, bg=FRAME_COLOR, highlightbackground=TEXT_COLOR, highlightthickness=3)
window_frame.pack(fill="both", expand=True, padx=50, pady=15)

# title bar
title_bar = tk.Frame(window_frame, bg=TITLE_COLOR)
title_bar.pack(fill="x")

title_label = tk.Label(title_bar, text="Alexa - Office Assistant", font=(FONT_NAME, 11, "bold"),
                       bg=TITLE_COLOR, fg="white")
title_label.pack(side="left", padx=8, pady=5)

close_btn = tk.Button(title_bar, text="X", width=2, font=(FONT_NAME, 9, "bold"),
                      bg=BUTTON_COLOR, fg=TEXT_COLOR, relief="raised", bd=2,
                      command=quit_app)
close_btn.pack(side="right", padx=4)

min_btn = tk.Button(title_bar, text="_", width=2, font=(FONT_NAME, 9, "bold"),
                    bg=BUTTON_COLOR, fg=TEXT_COLOR, relief="raised", bd=2,
                    command=root.iconify)
min_btn.pack(side="right")

# menu bar (just for decoration)
menu_bar = tk.Frame(window_frame, bg=FRAME_COLOR)
menu_bar.pack(fill="x")

for menu_name in ["File", "Edit", "View", "Help"]:
    tk.Label(menu_bar, text=menu_name, font=(FONT_NAME, 10),
             bg=FRAME_COLOR, fg=TEXT_COLOR).pack(side="left", padx=8, pady=3)

# cream page that holds the speech bubble
page = tk.Frame(window_frame, bg=PAGE_COLOR)
page.pack(fill="both", expand=True, padx=10, pady=(0, 10))

bubble = tk.Frame(page, bg=BUBBLE_COLOR, highlightbackground=TEXT_COLOR, highlightthickness=3)
bubble.pack(padx=20, pady=10, fill="both", expand=True)

# setup and punchline labels (fixed height so the buttons don't jump around)
setup_label = tk.Label(bubble, text="Hi! I'm Alexa.\nWould you like to hear a joke?",
                       font=(FONT_NAME, 12), bg=BUBBLE_COLOR, fg=TEXT_COLOR,
                       wraplength=400, justify="left", height=3, anchor="w")
setup_label.pack(padx=20, pady=(10, 5), fill="x")

punch_label = tk.Label(bubble, text="", font=(FONT_NAME, 12, "bold"),
                       bg=BUBBLE_COLOR, fg=TEXT_COLOR,
                       wraplength=400, justify="left", height=2, anchor="nw")
punch_label.pack(padx=20, pady=(0, 5), fill="x")

######################
###### BUTTONS #######
######################

joke_btn = tk.Button(bubble, text="Alexa tell me a Joke", font=(FONT_NAME, 11),
                     bg=BUTTON_COLOR, fg=TEXT_COLOR,
                     activebackground=BUTTON_HOVER, activeforeground=TEXT_COLOR,
                     disabledforeground=MUTED_COLOR, relief="raised", bd=2, pady=3,
                     command=tell_new_joke)
joke_btn.pack(fill="x", padx=20, pady=3)

punch_btn = tk.Button(bubble, text="Show Punchline", font=(FONT_NAME, 11),
                      bg=BUTTON_COLOR, fg=TEXT_COLOR,
                      activebackground=BUTTON_HOVER, activeforeground=TEXT_COLOR,
                      disabledforeground=MUTED_COLOR, relief="raised", bd=2, pady=3,
                      command=show_punchline)
punch_btn.pack(fill="x", padx=20, pady=3)

next_btn = tk.Button(bubble, text="Next Joke", font=(FONT_NAME, 11),
                     bg=BUTTON_COLOR, fg=TEXT_COLOR,
                     activebackground=BUTTON_HOVER, activeforeground=TEXT_COLOR,
                     disabledforeground=MUTED_COLOR, relief="raised", bd=2, pady=3,
                     command=tell_new_joke)
next_btn.pack(fill="x", padx=20, pady=3)

quit_btn = tk.Button(bubble, text="Quit", width=10, font=(FONT_NAME, 11),
                     bg=BUTTON_COLOR, fg=TEXT_COLOR,
                     activebackground=BUTTON_HOVER, activeforeground=TEXT_COLOR,
                     relief="raised", bd=2, pady=2, command=quit_app)
quit_btn.pack(pady=(5, 10))

punch_btn.config(state="disabled")                  # nothing to reveal or skip until a joke has been told
next_btn.config(state="disabled")

###############################
###### START THE PROGRAM ######
###############################

jokes = load_jokes()                                # load the jokes
if len(jokes) == 0:
    setup_label.config(text="Sorry, I couldn't find any jokes.")
    joke_btn.config(state="disabled")

# run window
root.mainloop()
