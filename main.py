from random import randint
from tkinter import *
import pandas

BACKGROUND_COLOR = "#B1DDC6"

random_word = {}
words_to_learn = []
exist_words = []


def pick_random_word():
    global random_word, exist_words
    try:
        words_data = pandas.read_csv("./data/words_to_learn.csv")

    except FileNotFoundError:
        words_data = pandas.read_csv("./data/french_words.csv")

    exist_words = words_data.to_dict(orient="records")
    words_count = len(exist_words)
    random_word = exist_words[randint(0, (words_count - 1))]


def pick_french_word():
    global random_word, flip_timer
    window.after_cancel(flip_timer)
    pick_random_word()
    canvas.itemconfig(card_face, image=front_image)
    french_word = random_word["French"]
    canvas.itemconfig(title_text, text="French", fill="black")
    canvas.itemconfig(word_text, text=french_word, fill="black")
    flip_timer = window.after(3000, show_english_translation, random_word)


def save_progress():
    global words_to_learn
    exist_words.remove(random_word)
    words_to_learn = exist_words
    words_to_learn = pandas.DataFrame(words_to_learn)
    words_to_learn.to_csv("./data/words_to_learn.csv", index=False)


def show_english_translation(french_word):
    canvas.itemconfig(card_face, image=back_image)
    english_word = french_word["English"]
    canvas.itemconfig(title_text, text="English", fill="white")
    canvas.itemconfig(word_text, text=english_word, fill="white")


def the_answer_is_correct():
    pick_french_word()
    save_progress()


def the_answer_is_wrong():
    pick_french_word()


window = Tk()
window.title("Flashy")
window.geometry("900x800")
window.config(padx=50, pady=50, background=BACKGROUND_COLOR)
flip_timer = window.after(3000, show_english_translation, random_word)
canvas = Canvas(width=800, height=526, background=BACKGROUND_COLOR, highlightthickness=0)
front_image = PhotoImage(file="./images/card_front.png")
back_image = PhotoImage(file="./images/card_back.png")
card_face = canvas.create_image(400, 265, image=front_image)
title_text = canvas.create_text(400, 150, text="Title", font=("Arial", 40, "italic"))
word_text = canvas.create_text(400, 263, text="Word", font=("Arial", 60, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

right_image = PhotoImage(file="./images/right.png")
correct_button = Button(image=right_image, height=100, width=100, highlightthickness=0, command=the_answer_is_correct)
correct_button.grid(row=1, column=1)

wrong_image = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=wrong_image, height=100, width=100, highlightthickness=0, command=the_answer_is_wrong)
wrong_button.grid(row=1, column=0)

pick_french_word()

window.mainloop()
