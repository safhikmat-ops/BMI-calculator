from tkinter import *
window = Tk()
window.title("BMI Calculator")
window.geometry("500x500")

weight_label = Label(window,text="Weight (kg)")
weight_label.grid(row=0,column=0,padx=40,pady=20)
weight_textbox = Entry(window)
weight_textbox.grid(row=1,column=0,padx=20,pady=10)

height_label = Label(window,text="Height (m)")
height_label.grid(row=0,column=1,padx=40,pady=20)
height_textbox = Entry(window)
height_textbox.grid(row=1,column=1,padx=20,pady=10)

def computeBMI():
    weight = float(weight_textbox.get())
    height = float(height_textbox.get())

    BMI = weight/height**2
    computedBMI_label = Label(window,text=BMI)
    computedBMI_label.grid(row=2,column=0,padx=40,pady=20)

    if BMI < 18.5:
        category_label = Label(window,text="Underweight")
        category_label.grid(row=2,column=1,padx=40,pady=20)
    elif BMI <= 24.9:
        category_label = Label(window,text="Normal weight")
        category_label.grid(row=2,column=1,padx=40,pady=20)
    elif BMI <= 29.9:
        category_label = Label(window,text="Overweight")
        category_label.grid(row=2,column=1,padx=40,pady=20)
    else:
        category_label = Label(window,text="Obese")
        category_label.grid(row=2,column=1,padx=40,pady=20)


computeBMIBtn = Button(window,text="Calculate BMI",command=computeBMI)
computeBMIBtn.grid(row=3,column=0,ipadx=130,columnspan=3,padx=20,pady=20)


window.mainloop()