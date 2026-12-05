from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

def topwin():
    top = Toplevel()
    top.geometry("180x180")
    top.title("top leevl window")
    lbl1 = Label(top, text="this is top level window")
    lbl1.pack()
    top.mainloop()

lbl2 = Label(root, text="this is the root window")
btn = Button(root, text="click here to open another window", command=topwin)

lbl2.pack()
btn.pack()
root.mainloop()
