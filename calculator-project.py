from tkinter import Tk, Entry, Button, StringVar

class Calculator:
    def __init__(self, master):
        master.title("Calculator")
        master.geometry('357x420+0+0')  
        master.config(bg='gray')       
        master.resizable(False, False)

        self.equation = StringVar()
        self.entry_value = ''

        Entry(master, width=16, font=('Arial', 20), bd=5, textvariable=self.equation).place(x=10, y=10)

       
        buttons = [
            ('(', 0, 50), (')', 90, 50), ('%', 180, 50), ('/', 270, 50),
            ('1', 0, 125), ('2', 90, 125), ('3', 180, 125), ('*', 270, 125),
            ('4', 0, 200), ('5', 90, 200), ('6', 180, 200), ('-', 270, 200),
            ('7', 0, 275), ('8', 90, 275), ('9', 180, 275), ('+', 270, 275),
            ('C', 0, 350), ('0', 90, 350), ('.', 180, 350), ('=', 270, 350)
        ]

        for (text, x_pos, y_pos) in buttons:
            if text == '=':
                Button(master, text=text, width=11, height=4, bg='black', fg='white', command=self.solve).place(x=x_pos, y=y_pos)
            elif text == 'C':
                Button(master, text=text, width=11, height=4, bg='red', fg='white', command=self.clear).place(x=x_pos, y=y_pos)
            else:
                Button(master, text=text, width=11, height=4, bg='white', command=lambda t=text: self.show(t)).place(x=x_pos, y=y_pos)

    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ''
        self.equation.set('')

    def solve(self):
        try:
            result = str(eval(self.entry_value))
            self.equation.set(result)
            self.entry_value = result
        except:
            self.equation.set("Error")
            self.entry_value = ''


if __name__ == "__main__":
    root = Tk()
    Calculator(root)
    root.mainloop()
