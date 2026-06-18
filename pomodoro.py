import tkinter as tk
from tkinter import ttk, messagebox

WORK, SHORT, LONG = 25*60, 5*60, 15*60

class Pomodoro:
    def __init__(self):
        self.root = tk.Tk()
        self.root.configure(bg="black")
        self.root.title("Pomodoro")
        self.root.geometry("220x180")

        self.time, self.break_time = WORK, SHORT
        self.work, self.count, self.running = True, 0, False

        self.lbl = tk.Label(self.root, font=("Arial", 32), bg="black", fg="lime")
        self.lbl.pack(pady=15)

        self.btn = ttk.Button(self.root, text="Start", command=self.toggle)
        self.btn.pack()

        self.show()
        self.root.mainloop()

    def start(self):
        if not self.running:
            self.running = True
            self.tick()

    def show(self):
        m, s = divmod(self.time if self.work else self.break_time, 60)
        self.lbl.config(text=f"{m:02}:{s:02}")

    def toggle(self):
        self.running = not self.running
        self.btn.config(text="pause" if self.running else "start")
        if self.running:
            self.tick()


    def tick(self):
        if not self.running:
            return

        if self.work:
            self.time -= 1
            if self.time <= 0:
                self.work = False
                self.count += 1
                self.break_time = LONG if self.count % 4 == 0 else SHORT
                messagebox.showinfo("Descanso", "Descanso largo" if self.count % 4 == 0 else "Descanso corto")
        else:
            self.break_time -= 1
            if self.break_time <= 0:
                self.work, self.time = True, WORK
                messagebox.showinfo("Trabajo", "Vuelve a trabajar")

        self.show()
        self.root.after(1000, self.tick)

Pomodoro()
