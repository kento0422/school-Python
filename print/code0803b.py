import tkinter as tk
import random

def btn1_click(event):
    root['bg']='blue'

def btn2_click(event):
    root['bg']='red'

def btn3_click(event):
    root['bg']='yellow'

def btn4_click(event):
    root['bg']='green'

def btn5_click(event):
    root['bg']='gold'

root=tk.Tk()
root.geometry('500x500')
root.title('GUIサンプル')

btn1=tk.Button(root,text='青')
btn1.place(x=50,y=0)
btn1.bind("<Button-1>",btn1_click)

btn2=tk.Button(root,text='赤')
btn2.place(x=100,y=0)
btn2.bind("<Button-1>",btn2_click)

btn3=tk.Button(root,text='黄')
btn3.place(x=150,y=0)
btn3.bind("<Button-1>",btn3_click)

btn4=tk.Button(root,text='緑')
btn4.place(x=200,y=0)
btn4.bind("<Button-1>",btn4_click)

btn5=tk.Button(root,text='金')
btn5.place(x=250,y=0)
btn5.bind("<Button-1>",btn5_click)

root.mainloop()