from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("500x500")

def msg():
    messagebox.showwarning("Alert", "A mysterious Virus from an unknown user has been Found. Pls contact: https://www.hp.com/us-en/shop/cat/laptops for more information.")

button = Button(root, text = "Scan for Virus", command = msg)
button.place(x = 200, y = 200)

root.mainloop()