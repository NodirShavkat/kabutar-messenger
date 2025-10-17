# ui.py
import tkinter as tk
from views import login, register, read_chat, send_message, create_chat, get_contacts, add_contact, current_user

class LoginWindow:
    def __init__(self):
        self.win = tk.Tk()
        self.win.title("Login")
        self.win.geometry("450x700")

        self.username_entry = self.add_entry("Username...")
        self.password_entry = self.add_entry("Password...")

        self.result_label = tk.Label(self.win, font=("Arial", 12))
        self.result_label.pack()
        
        tk.Button(self.win, font=("Arial", 18), text="Login", command=self.login).pack(pady=10)
        tk.Button(self.win, font=("Arial", 18), text="Register", command=self.register).pack(pady=10)

        self.win.mainloop()

    def add_entry(self, placeholder):
        entry = tk.Entry(self.win, font=("Arial", 18), fg="gray")
        entry.insert(0, placeholder)
        entry.bind("<FocusIn>", lambda e: self.on_entry_click(e, entry, placeholder))
        entry.bind("<FocusOut>", lambda e: self.on_focus_out(e, entry, placeholder))
        entry.pack(pady=10)
        return entry

    def on_entry_click(self, event, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, "end")
            entry.config(fg="black")

    def on_focus_out(self, event, entry, placeholder):
        if entry.get() == "":
            entry.insert(0, placeholder)
            entry.config(fg="gray")

    def login(self):
        massage, contacts = login(username = self.username_entry.get().lower(), 
                                  password = self.password_entry.get().lower())
        if massage == 'User successfully logged in':
            self.win.destroy()
            ContactWindow(contacts) 
        else:
            self.result_label.config(text=massage)

    def register(self):
        massage = register(self.username_entry.get(), self.password_entry.get())
        self.result_label.config(text=massage)

class ContactWindow:
    def __init__(self, contacts :list):
        self.contacts = contacts
        self.win = tk.Tk()
        self.win.title("Kabutar")
        self.win.geometry("450x700")

        tk.Label(self.win, font=("Arial", 18), text="Contacts").pack(fill="x")

        for name in contacts:
            self.add_button(name)

        tk.Button(self.win, 
                  font=("Arial", 18), 
                  text = "Logout", 
                  anchor="n", 
                  command=self.logout).pack()

        tk.Button(self.win, 
                  font=("Arial", 18), 
                  text = "Add contact", 
                  anchor="w", 
                  command=self.add_contact_btn).pack()

    def add_button(self, contact_name):
        tk.Button(self.win, font=("Arial", 18), text=contact_name, anchor="w", 
                  command=lambda c=contact_name: self.open_chat(c)).pack(fill="x")

    def open_chat(self, name):
        self.win.destroy()
        create_chat(name)
        ChatWindow(name)
    
    def logout(self):
        self.win.destroy()
        global current_user
        current_user = None
        LoginWindow()

    def add_contact_btn(self):
        AddContactWindow(self)

class AddContactWindow:
    def __init__(self, parent):
        self.parent = parent
        self.win = tk.Tk()
        self.win.title("Add contact")
        self.win.geometry("250x100")

        self.new_contact = tk.Entry(self.win, font=("Arial", 18))
        self.new_contact.pack()
        
        self.lb = tk.Label(self.win, font=("Arial", 11), text="")
        self.lb.pack()
        
        self.button = tk.Button(self.win, font=("Arial", 18), text="Add", command=self.send_username).pack()

    def send_username(self):
        text = add_contact(self.new_contact.get())
        
        if text != 'Successfulyy added contact':
            self.lb.config(text=text)
        else:
            self.win.destroy()
            self.parent.win.destroy()
            ContactWindow(get_contacts())
            

class ChatWindow:
    def __init__(self, name :str):
        self.name = name
        self.win = tk.Tk()
        self.win.title("Kabutar")
        self.win.geometry("450x700")

        tk.Label(self.win, font=("Arial", 18), text=self.name,).pack(fill="x")
        
        self.chat_text = tk.Text(self.win, wrap="word", font=("Arial", 12))
        self.chat_text.pack(expand=True, fill="both")
        
        self.chat_text.tag_configure("me", foreground="blue", justify="right")
        self.chat_text.tag_configure("other", foreground="green", justify="left")

        self.insert_text()

        self.messages_entry = tk.Entry(self.win, font=("Arial", 18))
        self.messages_entry.pack(fill="x")

        tk.Button(self.win, font=("Arial", 18), text="Send", command=self.send).pack(fill="x")
        tk.Button(self.win, font=("Arial", 18), text="Back", command=self.back).pack()

    def send(self):
        message = self.messages_entry.get()
        if not message.strip():
            return
        result = send_message(self.name, message)
        
        self.chat_text.insert("end", f"{result}\n", "me")
        self.messages_entry.delete(0, "end")

    def insert_text(self):
        messages_list = read_chat(self.name)
        for message_dict in messages_list:
            sender = message_dict.get("sender_id")
            text = message_dict.get("message")
            
            if sender != self.name:
                self.chat_text.insert("end", f"{text}\n", "me")
            else:
                self.chat_text.insert("end", f"{text}\n", "other")
    def back(self):
        self.win.destroy()
        ContactWindow(contacts = get_contacts())

open_login = LoginWindow()
