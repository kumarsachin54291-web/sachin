import tkinter as tk
from tkinter import messagebox
import math

root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("450x650")
root.configure(bg="#202124")
root.resizable(False, False)

display = tk.Entry(root, font=("Arial",22), justify="right")
display.pack(fill="both", padx=10, pady=20, ipady=15)

def click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        clear()
        display.insert(0, result)
    except:
        messagebox.showerror("Error", "Invalid Expression")

def square():
    try:
        value = float(display.get())
        clear()
        display.insert(0, value ** 2)
    except:
        messagebox.showerror("Error", "Invalid Input")

def sqrt():
    try:
        value = float(display.get())
        clear()
        display.insert(0, math.sqrt(value))
    except:
        messagebox.showerror("Error", "Invalid Input")

def sin():
    try:
        value = float(display.get())
        clear()
        display.insert(0, math.sin(math.radians(value)))
    except:
        messagebox.showerror("Error", "Invalid Input")

def cos():
    try:
        value = float(display.get())
        clear()
        display.insert(0, math.cos(math.radians(value)))
    except:
        messagebox.showerror("Error", "Invalid Input")

def tan():
    try:
        value = float(display.get())
        clear()
        display.insert(0, math.tan(math.radians(value)))
    except:
        messagebox.showerror("Error", "Invalid Input")

def log():
    try:
        value = float(display.get())
        clear()
        display.insert(0, math.log10(value))
    except:
        messagebox.showerror("Error", "Invalid Input")

btn = {
    "font": ("Arial",16),
    "width":5,
    "height":2,
    "bg":"#3c4043",
    "fg":"white"
}

frame = tk.Frame(root, bg="#202124")
frame.pack()

buttons = [
('7',1,0),('8',1,1),('9',1,2),('/',1,3),
('4',2,0),('5',2,1),('6',2,2),('*',2,3),
('1',3,0),('2',3,1),('3',3,2),('-',3,3),
('0',4,0),('.',4,1),('=',4,2),('+',4,3)
]

for (text,row,col) in buttons:
    if text == "=":
        tk.Button(frame, text=text, command=calculate, **btn).grid(row=row,column=col,padx=5,pady=5)
    else:
        tk.Button(frame, text=text, command=lambda t=text: click(t), **btn).grid(row=row,column=col,padx=5,pady=5)

frame2 = tk.Frame(root, bg="#202124")
frame2.pack(pady=15)

tk.Button(frame2, text="C", command=clear, **btn).grid(row=0,column=0,padx=5,pady=5)
tk.Button(frame2, text="x²", command=square, **btn).grid(row=0,column=1,padx=5,pady=5)
tk.Button(frame2, text="√", command=sqrt, **btn).grid(row=0,column=2,padx=5,pady=5)
tk.Button(frame2, text="log", command=log, **btn).grid(row=0,column=3,padx=5,pady=5)
tk.Button(frame2, text="sin", command=sin, **btn).grid(row=1,column=0,padx=5,pady=5)
tk.Button(frame2, text="cos", command=cos, **btn).grid(row=1,column=1,padx=5,pady=5)
tk.Button(frame2, text="tan", command=tan, **btn).grid(row=1,column=2,padx=5,pady=5)

root.mainloop()