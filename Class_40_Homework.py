from tkinter import *
from datetime import datetime

root = Tk()
root.title('Age Calculator')
root.geometry('400x400')

frame = Frame(master=root, height=200, width=360, bg='Cyan')
frame.place(x=20, y=0)

label1 = Label(frame, text='Date Today (auto):', bg='White', fg='Blue', width=25)
label1.place(x=20, y=20)

label2 = Label(frame, text='Birthday (YYYY-MM-DD):', bg='White', fg='Blue', width=25)
label2.place(x=20, y=80)
entry2 = Entry(frame)
entry2.place(x=220, y=80)

def display():
    try:   
        bday_str = entry2.get()
        bday = datetime.strptime(bday_str, '%Y-%m-%d')
        today = datetime.today()

        age = today.year - bday.year - ((today.month, today.day) < (bday.month, bday.day))

        greeting = f"Hello!\nYour birthday is: {bday.strftime('%Y-%m-%d')}\n"
        age_msg = f"Your age is {age} years old.\n"
        date_msg = f"Today's date is: {today.strftime('%Y-%m-%d')}\n"
        textbox.insert(END, greeting + age_msg + date_msg + '\n\n')
    
    except ValueError:
        textbox.insert(END, 'Please enter your birthday in YYYY-MM-DD format\n\n')

button = Button(text='Find your age!', bg='red', command=display)
button.place(x=130, y=200)

textbox = Text(bg='gray', fg='black')
textbox.place(x=20, y=250)

root.mainloop()