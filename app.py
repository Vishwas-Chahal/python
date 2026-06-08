from tkinter import *

class NLPApp:
    def __init__(self):
        self.root = Tk()
        self.root.title('Hacked')
        self.root.configure(bg='red')
        self.login_gui()  # ✅ call the method

    def login_gui(self):
        heading = Label(self.root, text='NLPApp')
        heading.pack(pady=(30, 30))
        heading.configure(font=('Arial', 24, 'bold'))

        label1 = Label(self.root, text='Email')
        label1.pack(pady=(10, 10))
        self.email_input = Entry(self.root, width=30)
        self.email_input.pack(pady=(5, 10), ipady=4)

        label2 = Label(self.root, text='Password')
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=30, show='*')
        self.password_input.pack(pady=(5, 10), ipady=4)

        button1 = Button(self.root, text='Login', width=10, height=1)
        button1.pack(pady=(10, 10))
        button2 = Button(self.root, text='Register', width=10, height=1)
        button2.pack(pady=(10, 10))

        self.root.mainloop()

nlp = NLPApp()