import tkinter as tk
from tkinter import messagebox

from lib.contact import ContactDatabase, Phone, Profession, Contact

root = tk.Tk()
db = ContactDatabase()



root.title("Contact Manager")
root.geometry("400x500")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack(fill="both", expand=True)

name_label = tk.Label(frame, text="Name")
name_label.grid(pady=5, padx=5, column=0, row=0, sticky="w")
name_entry = tk.Entry(frame)
name_entry.grid(pady=5, padx=5, column=1, row=0, sticky="ew")

phone_code_label = tk.Label(frame, text="Phone Code")
phone_code_label.grid(padx=5, pady=(10,0), column=0, row=1, sticky="w")
phone_code_entry = tk.Entry(frame)
phone_code_entry.grid(padx=5, column=0, row=2, sticky="ew")

phone_number_label = tk.Label(frame, text="Phone Number")
phone_number_label.grid(padx=5, pady=(10,0), column=1, row=1, sticky="w")
phone_number_entry = tk.Entry(frame)
phone_number_entry.grid(padx=5, column=1, row=2, sticky="ew")

profession_title_label = tk.Label(frame, text="Profession Title")
profession_title_label.grid(padx=5, pady=(20,0),column=0, row=3, sticky="w")
profession_title_entry = tk.Entry(frame)
profession_title_entry.grid(padx=5, column=0, row=4, sticky="ew")

profession_description_label = tk.Label(frame, text="Profession Description")
profession_description_label.grid(padx=5, pady=(20,0),column=1, row=3, sticky="w")
profession_description_entry = tk.Entry(frame)
profession_description_entry.grid(padx=5, column=1, row=4, sticky="ew")


def add_contact():
    name = name_entry.get()
    phone_code = phone_code_entry.get()
    phone_number = phone_number_entry.get()
    profession_title = profession_title_entry.get()
    profession_description = profession_description_entry.get()

    if name and phone_code and phone_number:
        phone = Phone(code=phone_code, number=phone_number)
        profession = Profession(title=profession_title, description=profession_description)
        contact = Contact(name=name, phone=phone, profession=profession)
        db.add_contact(contact)
        messagebox.showinfo("Success", "Contact added successfully!")
        clear_entries()
    else:
        messagebox.showwarning("Input Error", "Please enter all required fields.")

def clear_entries():
    name_entry.delete(0, tk.END)
    phone_code_entry.delete(0, tk.END)
    phone_number_entry.delete(0, tk.END)
    profession_title_entry.delete(0, tk.END)
    profession_description_entry.delete(0, tk.END)

def view_contacts():
    contacts_listbox.delete(0, tk.END)
    contacts = db.get_contacts()
    for contact in contacts:
        contacts_listbox.insert(
            tk.END, f"{contact.name} - +{contact.phone.code}{contact.phone.number} ({contact.profession.title} - {contact.profession.description})"
        )

add_button = tk.Button(frame, text="Add Contact", command=add_contact)
add_button.grid(pady=20, padx=5, row=5, column=0, sticky="ew")

view_button = tk.Button(frame, text="View Contacts", command=view_contacts)
view_button.grid(pady=20, padx=5, row=5, column=1, sticky="ew")

contacts_listbox = tk.Listbox(frame)
contacts_listbox.grid(pady=10, padx=5, columnspan=2, sticky="nsew")

frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=1)
root.mainloop()
