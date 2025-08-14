from tkinter import * 

root = Tk()
root.geometry('400x500')

l= Label(root, text="Header")
l.pack()
t= Text(root)
t.pack()
l1= Label(root, text="Footer")
l1.pack()

root.mainloop()