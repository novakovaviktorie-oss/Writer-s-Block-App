import tkinter as tk

#---- Initial setup-----#
window = tk.Tk()
window.title("V's Writing Block Desktop App")
window.geometry("1000x700+50+10")
#-----Variables----#
game_active = False
inactivity_timer_id = None
countdown_timer_id = None
time_remaining = 40
warning_timer_id=None

#-----Functions----#
def enable_screen():
    entry_text.config(state= tk.NORMAL)
    entry_text.bind("<<Modified>>", on_text_change)
    start_button.config(state=tk.DISABLED)

def on_text_change(event):
    global game_active

    if entry_text.edit_modified():
        count_words()

        if not game_active:
            game_active=True
            start_countdown()

        reset_inactivity_timer()
        entry_text.edit_modified(False)

def count_words():
    text = entry_text.get("1.0", "end-1c")
    word_count = len(text.split())
    word_count_label.config(text = f"Word Count: {word_count}")

def start_countdown():
    global time_remaining
    time_remaining = 40
    tick()

def tick():
    global time_remaining, countdown_timer_id

    if not game_active:
        return

    minutes = time_remaining // 60
    seconds = time_remaining % 60
    time_left_label.config(text = f"Time Left: {minutes:02d}:{seconds:02d}")
    if time_remaining<=0:
        trigger_win()
    else:
        time_remaining-=1
        countdown_timer_id = window.after(1000, tick)

def trigger_win():
    global game_active
    game_active=False
    cancel_all_timers()
    status_label.config(text = "You overcame your block! Take the text and save it.", fg="green")
    try_again_button.grid(row=5, column=0, pady=10)

def trigger_fail():
    global game_active
    game_active=False
    cancel_all_timers()
    entry_text.delete("1.0", tk.END)
    entry_text.config(state=tk.DISABLED)
    status_label.config(text="You stopped typing and lost your progress. Try again!", fg="red")
    time_left_label.config(text= "Time left: 00:00")
    try_again_button.grid(row=5, column=0, pady=10)

def cancel_all_timers():
    global inactivity_timer_id, countdown_timer_id
    if inactivity_timer_id is not None:
        window.after_cancel(inactivity_timer_id)
        inactivity_timer_id=None
    if countdown_timer_id is not None:
        window.after_cancel(countdown_timer_id)
        countdown_timer_id=None

def reset_inactivity_timer():
    global inactivity_timer_id, warning_timer_id

    if inactivity_timer_id is not None:
        window.after_cancel(inactivity_timer_id)
    if inactivity_timer_id is not None:
        window.after_cancel(inactivity_timer_id)

    entry_text.config(highlightthickness=2, highlightbackground="white")
    status_label.config(text="")

    warning_timer_id=window.after(2000, trigger_warning)
    inactivity_timer_id =  window.after(5000, trigger_fail)

def trigger_warning():
    entry_text.config(highlightthickness=3, highlightbackground="red")
    status_label.config(text= "Keep typing!!", fg="red")

def try_again():
    global game_active, time_remaining
    game_active=False
    time_remaining=120
    entry_text.config(state=tk.NORMAL)
    entry_text.delete("1.0", tk.END)
    entry_text.config(state=tk.DISABLED)
    status_label.config(text="")
    time_left_label.config(text="Time left: 02:00")
    word_count_label.config(text="Word Count: 0")
    start_button.config(state=tk.NORMAL)
    try_again_button.grid_remove()

#-------TYPING FRAME----------#
typing_frame = tk.Frame(window)
typing_frame.grid(row=2, column = 0, pady=10, sticky='n')

entry_text = tk.Text(typing_frame, width=110, height=18, font=("Consolas", 12), state=tk.DISABLED)
entry_text.pack(fill="both", expand=True)

#-------BUTTON FRAME----------#
button_frame = tk.Frame(window)
button_frame.grid(row=1, column= 0, pady=10, sticky='n')

start_button = tk.Button(button_frame, text= "Start typing", command=enable_screen)
start_button.pack(fill="both", expand=True)

#-------WORD-COUNT FRAME----------#
word_count_frame = tk.Frame(window)
word_count_frame.grid(row=3, column= 0, pady=10, sticky='n')

word_count_label = tk.Label(word_count_frame, text= "Word Count: ")
word_count_label.pack(fill="both", expand=True)

#-------Timers FRAME----------#
timers_frame = tk.Frame(window)
timers_frame.grid(row=4, column= 0, pady=10, sticky='n')

time_left_label = tk.Label(timers_frame, text= "Time Left: 02:00", font=("Consolas", 14))
time_left_label.pack(fill="both", expand=True)

#------- STATUS/TRY AGAIN-----#
status_label = tk.Label(window, text="", font=("Consolas", 13))
status_label.grid(row=5, column=0, pady=5)

try_again_button = tk.Button(window, text="Try Again", command=try_again)

window.mainloop()