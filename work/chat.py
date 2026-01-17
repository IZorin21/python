import tkinter as tk
from tkinter import Canvas, Scrollbar
from datetime import datetime
import random
import time
import threading


root = tk.Tk()
root.title("WhatsApp-Style Chat Bot")
root.geometry("400x600")
root.configure(bg="#f0f0f0")


canvas_frame = tk.Frame(root)
canvas_frame.pack(fill="both", expand=True, padx=10, pady=10)

canvas = Canvas(canvas_frame, bg="#f0f0f0")
scrollbar = Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

chat_frame = tk.Frame(canvas, bg="#f0f0f0")
canvas.create_window((0, 0), window=chat_frame, anchor='nw')

def update_scroll(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))

chat_frame.bind("<Configure>", update_scroll)


def create_bubble(msg, sender="user"):
    bubble_frame = tk.Frame(chat_frame, bg="#f0f0f0")
    bubble_frame.pack(anchor="w" if sender == "user" else "e", pady=5, padx=5, fill="x")

    bg_color = "#4caf50" if sender == "user" else "#e0e0e0"
    fg_color = "white" if sender == "user" else "black"
    bubble = tk.Label(bubble_frame, text=msg, bg=bg_color, fg=fg_color,
                      font=("Segoe UI", 11), wraplength=250, justify="left",
                      padx=10, pady=5, bd=0)
    bubble.pack(anchor="w" if sender == "user" else "e")
    

    bubble.configure(relief="solid", bd=0)
    update_scroll()


def bot_reply(msg):
    time.sleep(1.2) 
    msg = msg.lower()
    if "hello" in msg or "hi" in msg:
        response = "Hello! How are you?"
    elif "how are you" in msg:
        response = "I'm just a bot, but I'm doing fine!"
    elif "game" in msg:
        response = "I can play games with you! Try the number guessing game."
    elif "bye" in msg or "goodbye" in msg:
        response = "Goodbye! Talk to you later!"
    else:
        responses = [
            "Interesting!",
            "Tell me more.",
            "I see...",
            "Can you explain that?",
            "Haha, okay!"
        ]
        response = random.choice(responses)
    create_bubble(response, sender="bot")


def send_message(event=None):
    msg = user_input.get().strip()
    if msg != "":
        create_bubble(msg, sender="user")
        user_input.delete(0, "end")
        threading.Thread(target=bot_reply, args=(msg,)).start()


input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(fill="x", padx=10, pady=5)

user_input = tk.Entry(input_frame, font=("Segoe UI", 12))
user_input.pack(side="left", fill="x", expand=True, padx=(0,5))

send_btn = tk.Button(input_frame, text="Send", command=send_message,
                     bg="#2196f3", fg="white", font=("Segoe UI", 12), relief="flat")
send_btn.pack(side="right")

root.bind('<Return>', send_message)


root.mainloop()
