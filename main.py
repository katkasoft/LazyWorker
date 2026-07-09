import customtkinter as ctk
import pyautogui
from settings import *
import random
import time
import threading


def start():
    global is_running
    if not is_running:
        is_running = True
        btn.configure(text="Stop", fg_color="red")
        threading.Thread(target=work_loop, daemon=True).start()
    else:
        is_running = False
        btn.configure(text="Start", fg_color=["#3a7ebf", "#1f538d"])

def work_loop():
    while is_running:
        x = [int(width_from_input.get()), int(width_to_input.get())]
        y = [int(height_from_input.get()), int(height_to_input.get())]
        random_x = random.randint(*x)
        random_y = random.randint(*y)
        random_duration = random.randint(1,10)
        try:
            pyautogui.moveTo(random_x, random_y, duration=random_duration)
        except Exception as e:
            print("Error: ", e)
        for _ in range(int(interval_input.get())):
                if not is_running: break
                time.sleep(1)

is_running = False

app = ctk.CTk()
app.title("LazyWorker")

title = ctk.CTkLabel(app, text="LazyWorker", font=("Arial", 24, "bold"))
title.grid(row=0, column=0, padx=20, pady=20)

settings_frame = ctk.CTkFrame(app)
settings_frame.grid(row=1, column=0, padx=20, pady=20)

width_title = ctk.CTkLabel(settings_frame, text="Width range")
width_title.grid(row=0, column=0, padx=10, pady=0)

width_from_input = ctk.CTkEntry(settings_frame, placeholder_text="From...")
width_from_input.insert(0, width_from)
width_from_input.grid(row=1, column=0, padx=10, pady=10)

width_to_input = ctk.CTkEntry(settings_frame, placeholder_text="To...",)
width_to_input.insert(0, width_to)
width_to_input.grid(row=1, column=1, padx=10, pady=10)

height_title = ctk.CTkLabel(settings_frame, text="Height range")
height_title.grid(row=2, column=0, padx=10, pady=0)

height_from_input = ctk.CTkEntry(settings_frame, placeholder_text="From...")
height_from_input.insert(0, height_from)
height_from_input.grid(row=3, column=0, padx=10, pady=10)

height_to_input = ctk.CTkEntry(settings_frame, placeholder_text="To...")
height_to_input.insert(0, height_to)
height_to_input.grid(row=3, column=1, padx=10, pady=10)

interval_title = ctk.CTkLabel(settings_frame, text="Interval:")
interval_title.grid(row=4, column=0, padx=10, pady=20)

interval_input = ctk.CTkEntry(settings_frame, placeholder_text="Interval")
interval_input.insert(0, interval)
interval_input.grid(row=4, column=1, padx=10, pady=20)

btn = ctk.CTkButton(app, text="Start", command=start)
btn.grid(row=2, column=0, padx=20, pady=20)

app.mainloop()