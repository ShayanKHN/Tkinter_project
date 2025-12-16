from tkinter import * 
from tkinter.ttk import*
root = Tk()
root.geometry("500x300")
style= Style()
style.configure('TButton', font=('arial',10,'bold', 'italic','underline'),foreground='blue',width='30')
btn1=Button(root,text='gholipour-khoshnaghsh')
style= Style()
style.configure('TButton', font=('arial',10,'bold', 'italic','underline'),foreground='red',width='30')
btn1.grid(row=0,column=3,padx=200)

btn2=Button(root,text='Usefi')
btn2.grid(row=1,column=3,pady=10, padx=100)
root.mainloop()