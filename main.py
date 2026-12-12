"""Calculator Project
Author: ALDA 1405.9.20
"""

from customtkinter import *
from calc import Calculator

# this part is just for UI and here is nothing to write home about

calculator = Calculator()
window = CTk()

window.geometry("325x500")
window.title("Calculator")
window.resizable(False, False)


def calc_send(operator):
    calculator.get_number(operator=operator)
    result.configure(text=calculator.show_result())


def get_result():
    calculator.calc()
    result.configure(text=calculator.show_result())


result = CTkLabel(window, text="0", border_color="White", font=("", 30))
result.place(x=20, y=50)

CTkButton(window, text="%", width=75, height=50, command=lambda: calc_send("%")).place(
    x=5, y=175
)
CTkButton(
    window, text="CE", width=75, height=50, command=lambda: calc_send("CE")
).place(x=85, y=175)
CTkButton(window, text="C", width=75, height=50, command=lambda: calc_send("C")).place(
    x=165, y=175
)
CTkButton(window, text="⌫", width=75, height=50, command=lambda: calc_send("⌫")).place(
    x=245, y=175
)

CTkButton(
    window, text="¹⁄ₓ", width=75, height=50, command=lambda: calc_send("¹⁄ₓ")
).place(x=5, y=230)
CTkButton(
    window, text="x²", width=75, height=50, command=lambda: calc_send("x²")
).place(x=85, y=230)
CTkButton(
    window, text="²√x", width=75, height=50, command=lambda: calc_send("²√x")
).place(x=165, y=230)
CTkButton(window, text="/", width=75, height=50, command=lambda: calc_send("/")).place(
    x=245, y=230
)

CTkButton(
    window,
    text="7",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("7"),
).place(x=5, y=285)
CTkButton(
    window,
    text="8",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("8"),
).place(x=85, y=285)
CTkButton(
    window,
    text="9",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("9"),
).place(x=165, y=285)
CTkButton(window, text="X", width=75, height=50, command=lambda: calc_send("*")).place(
    x=245, y=285
)

CTkButton(
    window,
    text="4",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("4"),
).place(x=5, y=340)
CTkButton(
    window,
    text="5",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("5"),
).place(x=85, y=340)
CTkButton(
    window,
    text="6",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("6"),
).place(x=165, y=340)
CTkButton(window, text="-", width=75, height=50, command=lambda: calc_send("-")).place(
    x=245, y=340
)

CTkButton(
    window,
    text="1",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("1"),
).place(x=5, y=395)
CTkButton(
    window,
    text="2",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("2"),
).place(x=85, y=395)
CTkButton(
    window,
    text="3",
    fg_color="grey",
    width=75,
    height=50,
    command=lambda: calc_send("3"),
).place(x=165, y=395)
CTkButton(window, text="+", width=75, height=50, command=lambda: calc_send("+")).place(
    x=245, y=395
)

CTkButton(
    window, text="+/-", width=75, height=50, command=lambda: calc_send("+/-")
).place(x=5, y=450)
CTkButton(
    window,
    text="0",
    width=75,
    fg_color="grey",
    height=50,
    command=lambda: calc_send("0"),
).place(x=85, y=450)
CTkButton(window, text=".", width=75, height=50, command=lambda: calc_send(".")).place(
    x=165, y=450
)
CTkButton(window, text="=", width=75, height=50, command=get_result).place(x=245, y=450)

window.mainloop()
