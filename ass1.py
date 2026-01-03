from tkinter import *

def calculate():
    m1 = int(e1.get())
    m2 = int(e2.get())
    m3 = int(e3.get())

    total = m1 + m2 + m3
    avg = total / 3

    if avg >= 60:
        grade = "A"
    elif avg >= 50:
        grade = "B"
    elif avg >= 40:
        grade = "C"
    else:
        grade = "Fail"

    result.config(text="Total = " + str(total) +
                       "\nAverage = " + str(avg) +
                       "\nGrade = " + grade)

# Window
root = Tk()
root.title("Grade Calculator")
root.geometry("300x300")

Label(root, text="Student Grade Calculator").pack()

Label(root, text="Subject 1").pack()
e1 = Entry(root)
e1.pack()

Label(root, text="Subject 2").pack()
e2 = Entry(root)
e2.pack()

Label(root, text="Subject 3").pack()
e3 = Entry(root)
e3.pack()

Button(root, text="Calculate", command=calculate).pack(pady=10)

result = Label(root, text="")
result.pack()

root.mainloop()