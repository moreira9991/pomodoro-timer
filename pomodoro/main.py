from tkinter import *
import math
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
HAT_PATH = ASSETS_DIR / "hat.png"
BEEP_PATH = ASSETS_DIR / "beep.wav"

try:
    from pygame import mixer  # pip install pygame==2.5.2
    mixer.init() 
    BEEP_PATH = ASSETS_DIR / "beep.wav"
    # Load the beep sound only if the file exists; otherwise keep sound disabled
    BEEP = mixer.Sound(BEEP_PATH) if os.path.exists(BEEP_PATH) else None
except Exception as e:
    # If pygame is not installed or initialization fails, sound stays disabled
    print(f"[sound] disabled: {e}")
    BEEP = None


# --- UI/Theme constants
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
# Session durations in minutes
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# --- Global state -------------------------------------------------------------
# 'reps' counts the current session index within the 8-step Pomodoro cycle
# (1,3,5,7 = work; 2,4,6 = short break; 8 = long break)
reps = 0
timer = None
paused = False
remaining_time = 0

# ---- BEEP
# - Play the beep sound if available.
def play_beep() -> None:

    if BEEP is not None:
        try:
            BEEP.play()
        except Exception as e:
            print(f"[sound] play error: {e}")

# ---- TIMER RESET
# - Reset the UI and internal state:
# - Reset labels and check marks
# - Re-enable Start, disable Pause
def reset_time() -> None:
    global reps, paused, timer, remaining_time
    if timer is not None:
        try:
            window.after_cancel(timer)
        except Exception:
            pass
        timer = None
    # Reset UI labels
    title.config(text="Timer",fg=GREEN)
    canvas.itemconfig(timer_text,text="00:00")
    check_label.config(text="")
    reps=0

    paused = False
    remaining_time = 0
    # Make Start clickable again
    start_btt.config(state=NORMAL)
    # Keeps Pause button consistent after a reset; Pause goes back to disabled
    pause_btt.config(text="Pause")
    pause_btt.config(state=DISABLED)

# ---- TIMER MECHANISM 
# - Start the next session in the Pomodoro cycle
# - Disables Start to prevent multiple timers, enables Pause.
def start_timer() -> None:
    global reps, paused
    start_btt.config(state=DISABLED)
    pause_btt.config(state=NORMAL)

    reps += 1
    paused = False

    work_time=WORK_MIN*60
    short_break=SHORT_BREAK_MIN*60
    long_break=LONG_BREAK_MIN*60
    # Decide which session we are in based on 'reps'
    if reps in(1,3,5,7):
        count_down(work_time)
        title.config(text="Work",fg=GREEN)
    elif reps in (2,4,6):
        count_down(short_break)
        title.config(text="Break",fg=PINK)
    elif reps == 8:
        count_down(long_break)
        title.config(text="Break",fg=RED)
        # After a long break, the cycle restarts
        reps=0

# ---- PAUSE / RESUME
# - Toggle between paused and running states.
# - On pause: cancel scheduled tick, change button text to 'Resume'
# - On resume: restore button text to 'Pause' and continue countdown
def toggle_pause() -> None :
    global paused, timer
    if not paused:
        if timer is not None:
            try:
                window.after_cancel(timer)
            except Exception:
                pass
            timer = None
        paused = True
        pause_btt.config(text="Resume")
    else:
        paused = False
        pause_btt.config(text="Pause")   
        count_down(remaining_time)       



# ---- COUNTDOWN MECHANISM 
# Core countdown function
# - Updates the timer text every second
# - Obeys the 'paused' flag
# - When it hits zero, plays a beep and starts the next session
def count_down(count:int) -> None:
    global timer, remaining_time
    remaining_time = count

    count_min=math.floor(count/60)
    count_sec= count % 60
    # Format as mm:ss
    if count_sec ==0:
        count_sec="00"
    elif count_sec<10:
        count_sec=f"0{count_sec}"
    if count_min<10:
        count_min=f"0{count_min}"
    canvas.itemconfig(timer_text,text=f"{count_min}:{count_sec}")
    if count >0:
        if not paused:
            timer=window.after(1000,count_down,count-1)
        else:
            timer = None
    else:
        play_beep()
        start_timer()
        marks=""
        for _ in range(math.floor(reps/2)):
            marks+="✔"
            check_label.config(text=marks)

# ---- UI SETUP 
window=Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50,bg=YELLOW)
canvas=Canvas(width=200,height=224,bg=YELLOW,highlightthickness=0)
# Load background image (replace 'hat.png' with your own if desired)
hat_pic=PhotoImage(file=str(HAT_PATH))
canvas.create_image(100,52,image=hat_pic)
timer_text=canvas.create_text(100,130, text="00:00",fill=GREEN,font=(FONT_NAME,23,"bold"))


canvas.grid(column=1,row=1)

title=Label(text="Timer",fg=GREEN,bg=YELLOW,font=(FONT_NAME,30,"bold"))
title.grid(column=1,row=0)

check_label=Label(fg=GREEN,bg=YELLOW)
check_label.grid(column=1,row=3)

start_btt=Button(text="Start",command=start_timer)
start_btt.grid(column=0,row=2)

reset_btt=Button(text="Reset", command=reset_time)
reset_btt.grid(column=2,row=2)

pause_btt = Button(text ="Pause", command=toggle_pause)
pause_btt.grid (column=1,row=2)
pause_btt.config(state=DISABLED)

window.mainloop()