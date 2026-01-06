from tkinter import *

root=Tk()
root.title("Login app")
root.geometry("400x400")

frame=Frame(master=root,height=200,width=360,bg="cyan")
frame.place(x=20,y=0)
lbl1=Label(frame,text="Full name",bg="blue",fg="white",width=12)
lbl1.place(x=20,y=20)
name_entry=Entry(frame)
name_entry.place(x=150,y=20)
lbl2=Label(frame,text="email",bg="blue",fg="white",width=12)
lbl2.place(x=20,y=80)
email_entry=Entry(frame)
email_entry.place(x=150,y=80)
lbl3=Label(frame,text="Password",bg="blue",fg="white",width=12)
lbl3.place(x=20,y=140)
pass_entry=Entry(frame,show="*")
pass_entry.place(x=150,y=140)

def display():
    name=name_entry.get()
    greeting="Hey"+name
    msg="\n congrats for a brand new account"
    textbox.insert(END,greeting)
    textbox.insert(END,msg)

button=Button(text="create account",command=display,bg="red")
button.place(x=130,y=210)
textbox=Text(bg="yellow",fg="black")
textbox.place(y=250)

root.mainloop()