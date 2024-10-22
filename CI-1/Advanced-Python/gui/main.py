from tkinter import *

def calculate_sum():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    label3.config(text= f"{num1}+{num2} = {num1 + num2}")

def calculate_prod():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    label3.config(text= f"{num1}*{num2} = {num1 * num2}")


window = Tk()
window.title("Simple Sum Calculator")

window.geometry("500x500")
window.resizable(False, True)

label1 = Label(window, text="Valeur de A:", )
label1.grid(row=0, column=0)
entry1 = Entry(window)
entry1.grid(row=0, column=1)

label2 = Label(window, text="Valeur de B:",)
label2.grid(row=1, column=0)
entry2 = Entry(window)
entry2.grid(row=1, column=1)


label3 = Label(window, text="Result:", padx=8, pady=8)
label3.grid(row=2)

button = Button(window, text="+", command=calculate_sum, width=10)
button.grid(row=3, column=0)

button2 = Button(window, text="*", command=calculate_prod, width=10)
button2.grid(row=3, column=1)


window.mainloop()
