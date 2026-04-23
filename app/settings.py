from utils.fileHandler import resource_path
class Settings:
    def __init__(self):
        self.work_time = 25 * 60
        self.short_break = 5 * 60
        self.long_break = 15 * 60
        self.cycles = 4

        self.sound_enabled = True
        self.work_sound = ""
        self.break_sound = ""
        self.long_break_sound = ""

        # padrões
        self.default_work_sound = resource_path("assets/sounds/despertador-iphone.mp3")
        self.default_break_sound = resource_path("assets/sounds/despertador-iphone.mp3")
        self.default_long_sound = resource_path("assets/sounds/despertador-iphone.mp3")

        self.auto_start = False