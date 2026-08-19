from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"
current_card={}
flip_timer = None

# ---------------------------- LOAD DATA ------------------------------- #
try:
    data=pandas.read_csv("data/word-to_save.csv")
except FileNotFoundError:
    starting_data=pandas.read_csv("data/italin%20500%20word.csv")
    card_to_learn = starting_data.to_dict(orient="records")
else:
    card_to_learn = data.to_dict(orient="records")


# ---------------------------- FUNCTIONS ------------------------------- #
def new_card():
    global current_card,flip_timer

    if len(card_to_learn) == 0 :
        canvas.itemconfig(card,image=card_front_image)
        canvas.itemconfig(heading,text="finished",fill="black")
        canvas.itemconfig(title,text="congresh🫡" ,fill="black")
        return

    if flip_timer is not None:
        window.after_cancel(flip_timer)

    current_card = random.choice(card_to_learn)

    canvas.itemconfig(card,image=card_front_image)
    canvas.itemconfig(heading,text="italian",fill="black")
    canvas.itemconfig(title,text=current_card["Italian"],fill="black")

    flip_timer = window.after(3000,flip_card)

# this is the  flip card  funcation
def flip_card():
    canvas.itemconfig(card,image=card_back_image)
    canvas.itemconfig(heading, text="English", fill="white")
    canvas.itemconfig(title, text= current_card["English"], fill="white")

def right_answer():
    if current_card in card_to_learn:
        card_to_learn.remove(current_card)
        data=pandas.DataFrame(card_to_learn)
        data.to_csv("data/word-to_save.csv", index=False)


    new_card()

def wrong_answer():
    new_card()

# this the loop that going to keep runing untill  it was gpoing to be done


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Flash Card")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR,)

card_back_image = PhotoImage(file="images/card_back.png")
card_front_image = PhotoImage(file="images/card_front.png")
right_image = PhotoImage(file="images/right.png")
wrong_image = PhotoImage(file="images/wrong.png")

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR,highlightthickness=0)
card =canvas.create_image(400, 263, image=card_front_image)
canvas.grid(row=0, column=1,columnspan=2)

# this are the heading and titel
heading = canvas.create_text(
    400, 150,
    text="Italian",
    font=("Arial", 40, "italic"),
    fill="black"
)

title = canvas.create_text(
    400, 263,
    text="",
    font=("Arial", 60, "bold"),
    fill="black"
)
# this is the clock after 3 second it will flip  the  flash card
right_button = Button(image=right_image, highlightthickness=0,bg=BACKGROUND_COLOR,bd=0,relief="flat",activebackground=BACKGROUND_COLOR,command=right_answer)
right_button.grid(row=1, column=2)


wrong_button = Button(image=wrong_image, highlightthickness=0,bd=0,relief="flat", bg=BACKGROUND_COLOR,activebackground=BACKGROUND_COLOR,command=wrong_answer)
wrong_button.grid(row=1, column=1)





new_card()
window.mainloop()
