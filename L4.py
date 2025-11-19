from tkinter import *
W=Tk()
W.geometry("300x200")
W.config(bg="#2D2D3B")
W.resizable(False,False)
W.title("Temperature Calculator")

lbl1=Label(W, bg="#2D2D3B",fg="#c9c9de",text="Temperature Calculator",font=("Arial",13))
lbl1.pack()

lbl2=Label(W, bg="#2D2D3B",fg="#c9c9de",text="Enter Temperature:",font=("Arial",7))
lbl2.pack()

Entry1=Entry(W,bg="#3b3b49", fg="#c9c9de")
Entry1.pack()

var=IntVar(value=1)
Radiobutton(W,text="Celsius ⇒ Fahrenheit",variable=var,value=1, bg="#2D2D3B", fg="#c9c9de").pack()
Radiobutton(W,text="Fahrenheit ⇒ Celsius", variable=var, value=2, bg="#2D2D3B", fg="#c9c9de").pack()

btn1=Button(bg="#3b3b49", fg="#c9c9de", text="Convert")
btn1.pack()

lblOUTPUT=Label(W, bg="#2D2D3B", fg="#0B9419",text="PLACEHOLDER TEXT")
lblOUTPUT.pack()


W.mainloop()