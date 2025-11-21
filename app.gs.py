import tkinter
inventory=[]
main=tkinter.Tk()
main.geometry("700x400")

label=tkinter.Label(main,text='Välkommen till påsen')
label.pack(pady=20)
textbox=tkinter.Text(main,height=5)
textbox.pack()
input_text=tkinter.Entry(main)
input_text.pack(pady=20)
def add_to_bag(event=None):
    inventory.append(input_text.get())
    textbox.insert(tkinter.END, input_text.get() + '\n')
    print(inventory)
addbutton=tkinter.Button(main,text='Lägg till i påsen',command=lambda:inventory.append(input_text.get()))
addbutton.pack(pady=10)
quit_button= tkinter.Button(main,text='Avsluta',command=main.quit)
quit_button.pack(pady=20)

main.mainloop()