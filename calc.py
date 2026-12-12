"""Calculator Project
Author: ALDA 1405.9.20
"""

from tkinter import messagebox
import math


class Calculator:
    def __init__(self):
        self.operator = "0"

    def get_number(self, operator):
        """this function will get_number by send numbers and op to Calculator"""
        match operator:
            case "¹⁄ₓ":
                try:
                    if len(self.operator):
                        self.operator = 1 / float(self.operator)
                except ZeroDivisionError:
                    messagebox.showerror(f"can't div by 0")
            case "CE":
                self.operator = ""
            case "C":
                self.operator = ""
            case "⌫":
                self.backspace()
            case "x²":
                try:
                    if len(self.operator):
                        self.operator = math.pow(float(self.operator), 2)
                except ZeroDivisionError:
                    messagebox.showerror(f"can't div by 0")
            case "²√x":
                try:
                    if len(self.operator):
                        self.operator = math.sqrt(float(self.operator))
                except ZeroDivisionError:
                    messagebox.showerror(f"can't div by 0")
            case "+/-":
                try:
                    if len(self.operator):
                        self.operator = math.copysign(
                        math.fabs(float(self.operator)), -float(self.operator)
                    )
                except ZeroDivisionError:
                    messagebox.showerror(f"can't div by 0")
            case _:
                self.operator += operator
        self.show_result()

    def backspace(self) -> str:
        self.operator = str(self.operator)    
        self.operator = self.operator[: len(self.operator) - 1]
        self.show_result()

    def calc(self) -> str:
        try:
            self.operator = str(eval(self.operator))
            self.show_result()
        except ZeroDivisionError:
            messagebox.showerror(f"can't div by 0")

    def show_result(self):
        return self.operator
