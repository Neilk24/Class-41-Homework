from tkinter import *

root = Tk()

root.title('Inches to Centimetres')
root.geometry('400x300')

def convert():
    centimetres = float(entry.get()) * 2.54
    print(centimetres)
    text.insert(END, centimetres)

label = Label(text='Enter the length in inches: ')
label.pack()

entry = Entry()
entry.pack()

button = Button(text='Convert!', command=convert)
button.pack()

text = Text()
text.pack()

root.mainloop()