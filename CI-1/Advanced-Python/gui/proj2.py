from tkinter import *

window = Tk()
window.title("Exo")
window.geometry("300x500")
window.resizable(False, False)

def faire_action():
    entry2.delete(0, END)
    entry2.insert(0, entry1.get())
    entry3.delete(0, END)
    entry3.insert(0, str(len(entry1.get())))


label = Label(window, text="Inserer un text")
label.grid(row=0, padx=10, pady=10)

v1 = StringVar()
entry1 = Entry(textvariable=v1, width=45)
entry1.grid(row=1, padx=10, pady=10)



button = Button(window, text="Action", command=faire_action, width=38)
button.grid(row=2, padx=10, pady=10)

v2 = StringVar()
entry2 = Entry(textvariable=v2, width=45)
entry2.grid(row=3, padx=10, pady=10)

v3 = StringVar()
entry3 = Entry(textvariable=v3, width=45)
entry3.grid(row=4, padx=10, pady=10)

window.mainloop()