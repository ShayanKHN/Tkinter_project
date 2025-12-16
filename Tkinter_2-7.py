from Tkinter import *
from tkinter.ttk import *


root = Tk()
root.geometry('500x500')
s = Style()
s.configure('wild.TButton',
            background='black',
            foreground='white',
            highlightthickness='20',
            font=('Helvetica',18, 'bold'))
s.map('Wild.TButton',
      foreground=[('disabled','yellow'),
                  ('pressed','red')
                  ('active','blue')],
      background=[('disabled','magenta'),
                  ('pressed','!focus', 'cyan')
                  ('active','green')]
      highlightcolor=[('focus','green'),
                  ('!focus','red')]
      relief=[('pressed', 'groove',)
              ('!pressed','redge')])

