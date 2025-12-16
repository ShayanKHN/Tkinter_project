import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Button Hover and Press")
root.geometry("460x200")

style = ttk.Style()
style.theme_use('clam')  # Supports color changes

style.configure('Ali.TButton', foreground='white', font=('Helvetica', 18, 'bold'))
style.map('Ali.TButton',
          foreground=[('pressed', 'red')],
          background=[('!active', 'black'), ('active', 'gray'), ('pressed', 'green')])

style.configure('Shayan.TButton', foreground='white', font=('Helvetica', 18, 'bold'))
style.map('Shayan.TButton',
          foreground=[('pressed', 'blue')],
          background=[('!active', 'black'), ('active', 'gray'), ('pressed', 'yellow')])

style.configure('Hossein.TButton', foreground='white', font=('Helvetica', 18, 'bold'))
style.map('Hossein.TButton',
          foreground=[('pressed', 'green')],
          background=[('!active', 'black'), ('active', 'gray'), ('pressed', 'cyan')])

btn_ali = ttk.Button(root, text='Alireza Ghavami', style='Ali.TButton')
btn_shayan = ttk.Button(root, text='Shayan Khosh Naghsh', style='Shayan.TButton')
btn_hossein = ttk.Button(root, text='Mohammad Hosseini', style='Hossein.TButton')

btn_ali.grid(row=0, column=1, padx=100, pady=10)
btn_shayan.grid(row=1, column=1, padx=100, pady=10)
btn_hossein.grid(row=2, column=1, padx=100, pady=10)

root.mainloop()   

# from tkinter import *
# master = Tk()
# master.geometry("400x175")

# def sl():
#     id = v.get()
#     lbl1.configure(text=id)

# v = StringVar()
# v.set("Class")

# values = {
#     "name": "Alireza Ghavami, Shayan Khosh Naghsh, Mohammad Hosseini",
#     "id": "032132123121, 032675675675, 03223425568",
#     "course": "labaratory, computer, prograqmming"
# }

# lbl1 = Label(master, text="empty")
# lbl1.pack(side=TOP, ipady=10)

# for text, value in values.items():
#     Radiobutton(master, text=text, variable=v, value=value).pack(side=TOP, ipady=3)

# btn1 = Button(master, text="Change", command=sl)
# btn1.pack(side=TOP, ipady=3)

# master.mainloop()   