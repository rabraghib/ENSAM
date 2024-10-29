import sqlite3

class Phone:
    def __init__(self, code, number):
        self.code = code
        self.number = number

class Profession:
    def __init__(self, title, description):
        self.title = title
        self.description = description

class Contact:
    def __init__(self, name, phone, profession):
        self.name = name
        self.phone = phone  # Instance of Phone class
        self.profession = profession  # Instance of Profession class


class ContactDatabase:
    def __init__(self, db_name="contacts.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS phone (
                id INTEGER PRIMARY KEY,
                code TEXT NOT NULL,
                number TEXT NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS profession (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                description TEXT NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                phone_id INTEGER NOT NULL,
                profession_id INTEGER NOT NULL,
                FOREIGN KEY (phone_id) REFERENCES phone (id),
                FOREIGN KEY (profession_id) REFERENCES profession (id)
            )
        """)
        self.conn.commit()

    def add_contact(self, contact):
        # search for phone in the database 
        self.cursor.execute("SELECT id FROM phone WHERE code=? AND number=?", (contact.phone.code, contact.phone.number))
        phone_id = self.cursor.fetchone()
        if phone_id is None:
            self.cursor.execute("INSERT INTO phone (code, number) VALUES (?, ?)", (contact.phone.code, contact.phone.number))
            phone_id = self.cursor.lastrowid
        else:
            phone_id = phone_id[0]
        # search for profession in the database
        self.cursor.execute("SELECT id FROM profession WHERE title=?", (contact.profession.title,))
        profession_id = self.cursor.fetchone()
        if profession_id is None:
            self.cursor.execute("INSERT INTO profession (title, description) VALUES (?, ?)", (contact.profession.title, contact.profession.description))
            profession_id = self.cursor.lastrowid
        else:
            profession_id = profession_id[0]
        # add contact to the database
        self.cursor.execute("INSERT INTO contacts (name, phone_id, profession_id) VALUES (?, ?, ?)", (contact.name, phone_id, profession_id))

        self.conn.commit()

    def get_contacts(self):
        self.cursor.execute("""
            SELECT c.name, p.code, p.number, pr.title, pr.description
            FROM contacts c
            JOIN phone p ON c.phone_id = p.id
            JOIN profession pr ON c.profession_id = pr.id
        """)
        contacts = []
        for row in self.cursor.fetchall():
            phone = Phone(row[1], row[2])
            profession = Profession(row[3], row[4])
            contact = Contact(row[0], phone, profession)
            contacts.append(contact)
        return contacts

    def __del__(self):
        self.conn.close()
