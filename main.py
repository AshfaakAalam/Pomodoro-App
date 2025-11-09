# import sys
from tkinter import *


# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
checkmark = "✓"
countdown_timer = None


WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 1

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global countdown_timer
    window.after_cancel(countdown_timer)
    timer.config(text= "TIMER" ,width=15, height=1, font=(FONT_NAME, 35, 'bold'), bg=YELLOW , fg=GREEN)

    canvas.itemconfig(timer_text , text="00:00")
    checkmark_label.config(text='')

    global reps
    reps=1





# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps

    if reps % 8 ==0:
        timer.config(text="LONG BREAK" , fg=RED)
        countdown(LONG_BREAK_MIN*60)
    elif reps%2 ==0:
        timer.config(text="SHORT BREAK" , fg=PINK)
        countdown(SHORT_BREAK_MIN*60)
    else:
        timer.config(text="WORK" , fg=GREEN)
        countdown(WORK_MIN*60)


    reps+=1



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):
    if count >= 0:
        count_min = count//60   # Gotta use the floor function
        count_sec = count%60

        if 0 <= count_sec <= 9:
            count_sec = f"0{count_sec}"
        if 0 <= count_min <= 9:
            count_min = f"0{count_min}"

        canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

        global countdown_timer
        countdown_timer = window.after(1000 , countdown , count-1)   #call a specific function after this
                                                                     # many milliseconds and also pass on
                                                                     #the *args into the function called

    else:
        global reps
        work_sessions = (reps//2)
        marks = ''
        for i in range(0,work_sessions):
            marks+= checkmark
        checkmark_label.config(text=marks)

        start_timer()




# ---------------------------- UI SETUP ------------------------------- #
window = Tk()

window.title("POMODORO")
window.config(padx=100 , pady=50 , bg=YELLOW)

timer = Label(text= 'Timer' ,fg=GREEN)
timer.config(width=15 , height=1 , font=(FONT_NAME , 35 , 'bold') , bg=YELLOW)
timer.grid(row=0 , column= 1)

canvas = Canvas(height=224 , width=200 , bg=YELLOW , highlightthickness=0)
image = PhotoImage(file="tomato.png")
canvas.create_image(100 , 112, image=image)
timer_text = canvas.create_text(100,130 , text="00:00" , fill="white" , font=(FONT_NAME, 30 ,'bold'))

canvas.grid(row=1 , column= 1)

start_button = Button(text="Start", font=(FONT_NAME , 14 , 'bold') , command=start_timer)

start_button.grid(row=2 , column =0)

reset_button = Button(text="Reset" , font=(FONT_NAME , 14 , 'bold') , command=reset_timer )

reset_button.grid(row=2 , column= 2)

checkmark_label = Label(fg=GREEN , highlightthickness=0 , width=25 , height=5, bg=YELLOW , font=("arial" , 18,"bold"))
checkmark_label.grid(row=2 , column=1)


window.mainloop()