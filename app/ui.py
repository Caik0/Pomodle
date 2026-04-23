import os
import customtkinter as ctk

from PIL import Image
from app.timer import PomodoroTimer
from tkinter import filedialog
from app.settings import Settings
from utils.audio import play_sound
from utils.fileHandler import resource_path


class PomodoroApp:
    def __init__(self, root):
        self.settings = Settings()
        self.timer = PomodoroTimer()
        self.root = root
        self.root.title("Pomodoro")
        self.root.minsize(370, 270)
        self.root.maxsize(670, 540)

        self.image = ctk.CTkImage(
            light_image=Image.open(resource_path("assets/img/tomato.png")),
            dark_image=Image.open(resource_path("assets/img/tomato.png")),
            size=(80, 80),
        )

        self.image_label = ctk.CTkLabel(root, image=self.image, text="")
        self.image_label.pack(pady=5)

        self.label = ctk.CTkLabel(root, text=self.format_time(), font=("Arial", 48))
        self.label.pack(pady=20)

        self.frame = ctk.CTkFrame(root)
        self.frame.pack(pady=10)

        self.start_btn = ctk.CTkButton(
            self.frame,
            text="Start",
            cursor="hand2",
            fg_color="#FD4948",
            hover_color="#FF2929",
            font=("Arial", 25),
            command=self.start,
        )
        self.start_btn.grid(row=0, column=0, padx=3, pady=3)

        self.pause_btn = ctk.CTkButton(
            self.frame,
            text="Pause",
            cursor="hand2",
            fg_color="#FD4948",
            hover_color="#FF2929",
            font=("Arial", 25),
            command=self.pause,
        )
        self.pause_btn.grid(row=0, column=1, padx=3, pady=3)

        self.skip_btn = ctk.CTkButton(
            self.frame,
            text="Skip",
            cursor="hand2",
            fg_color="#FD4948",
            hover_color="#FF2929",
            font=("Arial", 25),
            command=self.skip,
        )
        self.skip_btn.grid(row=1, column=0, padx=3, pady=3)

        self.reset_btn = ctk.CTkButton(
            self.frame,
            text="Reset",
            cursor="hand2",
            fg_color="#FD4948",
            hover_color="#FF2929",
            font=("Arial", 25),
            command=self.reset,
        )
        self.reset_btn.grid(row=1, column=1, padx=3, pady=3)

        self.settings_btn = ctk.CTkButton(
            root, text="Settings", cursor="hand2", command=self.toggle_settings
        )
        self.settings_btn.pack(fill="x", padx=5, pady=10)

        self.settings_frame = ctk.CTkFrame(root)

        self.audio_title = ctk.CTkLabel(
            self.settings_frame, text="Áudios", font=("Arial", 16, "bold")
        )
        self.audio_title.pack(pady=(10, 5))

        self.work_audio_entry = self.create_audio_selector(
            "Work", self.select_work_audio
        )
        self.break_audio_entry = self.create_audio_selector(
            "Break", self.select_break_audio
        )
        self.long_audio_entry = self.create_audio_selector(
            "Long Break", self.select_long_audio
        )

        self.settings_visible = False

    def format_time(self):
        t = self.timer.time_left
        return f"{t // 60:02}:{t % 60:02}"

    def update_timer(self):
        new_state = self.timer.tick()

        if new_state:  # mudou de estado
            self.handle_state_change(new_state)

        self.label.configure(text=self.format_time())

        if self.timer.running:
            self.root.after(1000, self.update_timer)

    def start(self):
        if not self.timer.running:
            self.timer.start()

            self.handle_state_change(self.timer.state)

            self.update_timer()

    def pause(self):
        self.timer.pause()

    def reset(self):
        self.timer.reset()
        self.label.configure(text=self.format_time())

    def toggle_settings(self):
        if self.settings_visible:
            self.settings_frame.pack_forget()
        else:
            self.settings_frame.pack(fill="x", padx=10, pady=10)
        self.settings_visible = not self.settings_visible

    def create_audio_selector(self, label_text, command):
        frame = ctk.CTkFrame(self.settings_frame)
        frame.pack(fill="x", padx=10, pady=5)

        label = ctk.CTkLabel(frame, text=label_text)
        label.pack(side="left", padx=5)

        entry = ctk.CTkEntry(frame)
        entry.pack(side="left", expand=True, fill="x", padx=5)

        button = ctk.CTkButton(
            frame,
            text="Select",
            cursor="hand2",
            width=100,
            command=lambda: command(entry),
        )
        button.pack(side="right", padx=5)

        return entry

    def select_work_audio(self, entry):
        path = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")]
        )
        if path and os.path.exists(path):
            entry.delete(0, "end")
            entry.insert(0, path)
            self.settings.work_sound = path

    def select_break_audio(self, entry):
        path = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")]
        )
        if path and os.path.exists(path):
            entry.delete(0, "end")
            entry.insert(0, path)
            self.settings.break_sound = path

    def select_long_audio(self, entry):
        path = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")]
        )
        if path and os.path.exists(path):
            entry.delete(0, "end")
            entry.insert(0, path)
            self.settings.long_break_sound = path

    def handle_state_change(self, state):
        if state == "work":
            sound = self.get_sound(
                self.settings.work_sound, self.settings.default_work_sound
            )
            self.root.title("Pomodoro - Focus")

        elif state == "short_break":
            sound = self.get_sound(
                self.settings.break_sound, self.settings.default_break_sound
            )
            self.root.title("Pomodoro - Short Break")

        elif state == "long_break":
            sound = self.get_sound(
                self.settings.long_break_sound, self.settings.default_long_sound
            )
            self.root.title("Pomodoro - Long Break")

        play_sound(sound)

    def get_sound(self, custom, default):
        return custom if custom and os.path.exists(custom) else default
    
    def skip(self):
        new_state = self.timer.skip()

        if new_state:
            self.handle_state_change(new_state)

        self.label.configure(text=self.format_time())
