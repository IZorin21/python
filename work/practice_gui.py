import tkinter as tk
import random
import time

# -------------------- Main Application --------------------
class NumberGuessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # -------------------- Frames --------------------
        self.frames = {}
        for F in (MainMenu, Instructions, GameFrame):
            frame = F(self.root, self)
            self.frames[F] = frame
            frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.show_frame(MainMenu)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()


# -------------------- Main Menu --------------------
class MainMenu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#2c3e50")
        self.controller = controller

        tk.Label(self, text="Number Guessing Game", font=("Segoe UI", 24, "bold"),
                 fg="white", bg="#2c3e50").pack(pady=50)

        self.create_button("Start Game", lambda: controller.show_frame(GameFrame)).pack(pady=15)
        self.create_button("Instructions", lambda: controller.show_frame(Instructions)).pack(pady=15)
        self.create_button("Exit", controller.root.destroy).pack(pady=15)

    def create_button(self, text, command):
        # Rounded button simulation using Canvas
        btn = tk.Button(self, text=text, command=command,
                        font=("Segoe UI", 14, "bold"), fg="white", bg="#3498DB",
                        activebackground="#2980B9", bd=0, relief="flat", padx=20, pady=10)
        return btn


# -------------------- Instructions --------------------
class Instructions(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#16a085")
        self.controller = controller

        tk.Label(self, text="Instructions", font=("Segoe UI", 20, "bold"),
                 fg="white", bg="#16a085").pack(pady=20)

        instructions = (
            "1. Choose a number range.\n"
            "2. Try to guess the number within allowed attempts.\n"
            "3. You have 60 seconds to guess.\n"
            "4. Hints appear after 3 wrong guesses."
        )
        tk.Label(self, text=instructions, font=("Segoe UI", 14),
                 fg="white", bg="#16a085", justify="left").pack(pady=20)

        tk.Button(self, text="Back to Menu", font=("Segoe UI", 14, "bold"),
                  fg="white", bg="#3498DB", activebackground="#2980B9",
                  bd=0, relief="flat", command=lambda: controller.show_frame(MainMenu)).pack(pady=20)


# -------------------- Game Frame --------------------
class GameFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#34495e")
        self.controller = controller

        self.info_label = tk.Label(self, text="", font=("Segoe UI", 14), fg="white", bg="#34495e")
        self.info_label.pack(pady=20)

        self.entry = tk.Entry(self, font=("Segoe UI", 14))
        self.entry.pack(pady=10)

        self.feedback_label = tk.Label(self, text="", font=("Segoe UI", 14), fg="yellow", bg="#34495e")
        self.feedback_label.pack(pady=10)

        self.submit_btn = tk.Button(self, text="Submit Guess", font=("Segoe UI", 14, "bold"),
                                    fg="white", bg="#3498DB", activebackground="#2980B9",
                                    bd=0, relief="flat", padx=10, pady=5, command=self.check_guess)
        self.submit_btn.pack(pady=10)

        tk.Button(self, text="Back to Menu", font=("Segoe UI", 14, "bold"),
                  fg="white", bg="#3498DB", activebackground="#2980B9",
                  bd=0, relief="flat", command=lambda: controller.show_frame(MainMenu)).pack(pady=20)

        self.max_attempts = 7
        self.low = 1
        self.high = 50
        self.number = random.randint(self.low, self.high)
        self.attempts = 0
        self.start_time = time.time()

        self.reset_game()

    def reset_game(self):
        self.attempts = 0
        self.start_time = time.time()
        self.number = random.randint(self.low, self.high)
        self.feedback_label.config(text="")
        self.info_label.config(text=f"Guess the number between {self.low} and {self.high}. Attempts: {self.attempts}/{self.max_attempts}")
        self.submit_btn.config(state="normal")

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            self.feedback_label.config(text="Enter a valid number!", fg="red")
            return

        self.attempts += 1
        elapsed = time.time() - self.start_time
        if elapsed > 60:
            self.feedback_label.config(text=f"Time's up! Number was {self.number}.", fg="red")
            self.submit_btn.config(state="disabled")
            return

        if guess == self.number:
            self.feedback_label.config(text=f"Correct! The number was {self.number}.", fg="green")
            self.submit_btn.config(state="disabled")
        elif guess > self.number:
            self.feedback_label.config(text=f"Too high! Attempts left: {self.max_attempts - self.attempts}", fg="red")
        else:
            self.feedback_label.config(text=f"Too low! Attempts left: {self.max_attempts - self.attempts}", fg="red")

        self.info_label.config(text=f"Attempts: {self.attempts}/{self.max_attempts}")
        self.entry.delete(0, tk.END)

        if self.attempts == 3:
            hint = "even" if self.number % 2 == 0 else "odd"
            self.feedback_label.config(text=self.feedback_label.cget("text") + f" Hint: The number is {hint}.")


# -------------------- Run App --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = NumberGuessGame(root)
    root.mainloop()
