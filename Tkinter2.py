from tkinter import Tk
from tkinter.ttk import Button, Style

root = Tk()
root.geometry("500x300")

# Initialize style
style = Style()

# Use a theme that supports 3D appearance
style.theme_use('alt')  # or 'classic', 'default'

# Define custom styles for each button
style.configure(
    'Green.TButton',
    font=('Arial', 10, 'bold', 'italic'),
    background='green',
    foreground='white'
)
style.map('Green.TButton',
          background=[('active', 'darkgreen')],
          relief=[('pressed', 'sunken'), ('!pressed', 'raised')]
)

style.configure(
    'Blue.TButton',
    font=('Arial', 10, 'bold', 'italic'),
    background='blue',
    foreground='white'
)
style.map('Blue.TButton',
          background=[('active', 'darkblue')],
          relief=[('pressed', 'sunken'), ('!pressed', 'raised')]
)

style.configure(
    'Red.TButton',
    font=('Arial', 10, 'bold', 'italic'),
    background='red',
    foreground='white'
)
style.map('Red.TButton',
          background=[('active', 'darkred')],
          relief=[('pressed', 'sunken'), ('!pressed', 'raised')]
)

# Create buttons with 3D effect and colored backgrounds
btn1 = Button(root, text='Ghavami', style='Green.TButton')
btn1.grid(row=0, column=3, padx=200, pady=10)

btn2 = Button(root, text='Khoshnaghsh', style='Blue.TButton')
btn2.grid(row=1, column=3, pady=10, padx=100)

btn3 = Button(root, text='Hoseiny', style='Red.TButton')
btn3.grid(row=2, column=3, pady=10, padx=100)

root.mainloop()   