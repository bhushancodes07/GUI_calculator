import tkinter as tk


def press(val):
    global expression
    expression += str(val)
    equation.set(expression)

def equalpress():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

def create_circle_button(root, text, row, col, command, bg_color):
    canvas = tk.Canvas(root, width=70, height=70, bg="white", highlightthickness=0)
    canvas.grid(row=row, column=col, padx=5, pady=5)

    circle = canvas.create_oval(5, 5, 65, 65, fill=bg_color, outline="")

    canvas.create_text(35, 35, text=text, fill="white", font=('Arial', 14, 'bold'))

    canvas.bind("<Button-1>", lambda event: command())


root = tk.Tk()
root.title("SIMPLE GUI CALCULATOR")
root.configure(bg="white")

expression = ""
equation = tk.StringVar()


entry = tk.Entry(root, textvariable=equation, font=('Arial', 20),
                 bd=10, insertwidth=2, width=14, borderwidth=4, justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=10)


buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]


for (text, row, col) in buttons:
    if text in ['+', '-', '*', '/', '=']:
        create_circle_button(root, text, row, col,
                             lambda t=text: equalpress() if t == '=' else press(t),
                             "orange")
    else:
        create_circle_button(root, text, row, col,
                             lambda t=text: press(t),
                             "gray")

clear_btn = tk.Button(root, text="AC", bg="red", fg="white",
                      font=('Arial', 14), command=clear)
clear_btn.grid(row=5, column=0, columnspan=4, sticky="we", pady=10)

root.mainloop()