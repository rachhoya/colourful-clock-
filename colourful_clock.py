from tkinter import *
from time import *
import random

window=Tk()
window.config(background="steelblue1")
window.title("Digital Clock")

colours=["red","blue","green","pink","purple","orange"]

def show_time():
    string=strftime('%H:%M:%S %p')
    list1=random.choice(colours)
    time_lbl.config(text=string,bg=list1)
    time_lbl.after(1000,show_time)

time_lbl=Label(window,font=("Calibri",40,"bold"),fg="white")
time_lbl.pack(anchor="center")

show_time()
window.mainloop()