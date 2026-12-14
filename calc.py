"""Calculator Project
Author: ALDA 1405.9.20
"""

from tkinter import messagebox
import math


class Calculator:
    """this class is the logic of the calculator"""

    # after user click the buttons numbers save in this variable.

    def __init__(self):
        self.operator = ""

    # with this method i get buttons values and do some computations on it depends on the value
    def get_number(self, operator):
        """this method will get_number by send numbers and op to Calculator"""
        match operator:
            case "¹⁄ₓ":
                try:
                    if len(str(self.operator)):
                        self.operator = 1 / float(self.operator)
                except ZeroDivisionError:
                    messagebox.showerror("Error", "div by zero")
                except ValueError:
                    messagebox.showerror("Error", "invalid input")
            case "CE":
                self.operator = ""
            case "C":
                self.operator = ""
            case "⌫":
                self.backspace()
            case "x²":
                try:
                    if len(str(self.operator)):
                        self.operator = math.pow(float(self.operator), 2)
                except ValueError:
                    messagebox.showerror("Error", "invalid input")
            case "²√x":
                try:
                    if len(str(self.operator)):
                        self.operator = math.sqrt(float(self.operator))
                except ValueError:
                    messagebox.showerror("Error", "invalid input")
            case "+/-":
                try:
                    if len(str(self.operator)):
                        self.operator = math.copysign(
                            math.fabs(float(self.operator)), -float(self.operator)
                        )
                except ValueError:
                    messagebox.showerror("Error", "invalid input")
            case _:
                self.operator = str(self.operator)
                self.operator += str(operator)
        self.show_result()

    # with slicing i remove the last char with this method
    def backspace(self):
        """ths method will delete the last char"""
        self.operator = str(self.operator)
        self.operator = self.operator[: len(self.operator) - 1]
        self.show_result()

    # with using eval i calculate the value
    def calc(self):
        """this method will calculate"""
        try:
            if len(self.operator) <= 0:
                messagebox.showerror("Error", "empty")
                return
            self.operator = str(eval(self.operator))
        except ZeroDivisionError:
            messagebox.showerror("Error", "div by zero")
        except SyntaxError:
            messagebox.showerror("Error", "invalid expression")
        except NameError:
            messagebox.showerror("Error", "invalid expression")

    # with this method i return the last value in the calculator
    def show_result(self):
        """this method will show the current value in calculator"""
        return self.operator
