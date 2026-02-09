import random
from tkinter import *
import pandas

BACKGROUND_COLOR = "#B1DDC6"

print(BACKGROUND_COLOR)

try:
    df = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    df = pandas.read_csv("data/french_words.csv")

to_learn = df.to_dict(orient="records",)

current_card = {}

def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    card_canvas.itemconfig(card_title, text="French", fill="black")
    card_canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    card_canvas.itemconfig(card_background, image=card_front_image)
    flip_timer = window.after(3000, func=flip_card)


def flip_card():
    card_canvas.itemconfig(card_title, text="English", fill="white")
    card_canvas.itemconfig(card_background,image= card_back_image,)
    card_canvas.itemconfig(card_word, text=current_card["English"], fill="white")

def is_known():
    global current_card, flip_timer
    to_learn.remove(current_card)
    print(len(to_learn))
    pandas.DataFrame(to_learn).to_csv("data/words_to_learn.csv", index=False)
    next_card()

window = Tk()
window.title("Flash Card App")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

flip_timer = window.after(3000, func=flip_card)


card_canvas = Canvas(width=800, height=526, background=BACKGROUND_COLOR, highlightthickness=0)
card_canvas.grid(row=0, column=0, columnspan=2)

card_front_image = PhotoImage(file="images/card_front.png", width=800, height=526)
card_back_image = PhotoImage(file="images/card_back.png")
card_background = card_canvas.create_image(400, 263,  image=card_front_image, )
card_title = card_canvas.create_text(400, 150,text="Title", font=("Ariel", 40, "italic"))
card_word = card_canvas.create_text(400, 263,text="Word", font=("Ariel", 60, "bold"))



wrong_image = PhotoImage(file="images/wrong.png")
unknown_button = Button(image=wrong_image, highlightthickness=0, command=next_card)
unknown_button.grid(row=1, column=0)

right_image = PhotoImage(file="images/right.png")
check_button = Button(image=right_image, highlightthickness=0, command=is_known)
check_button.grid(row=1, column=1)


next_card()

window.mainloop()