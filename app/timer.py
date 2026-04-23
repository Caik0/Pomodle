class PomodoroTimer:
    def __init__(self, work=25*60, short_break=5*60, long_break=15*60, cycles=4):
        self.work_time = work
        self.short_break = short_break
        self.long_break = long_break
        self.cycles = cycles

        self.current_cycle = 0
        self.state = "work"  # work, short_break, long_break

        self.time_left = self.work_time
        self.running = False

    def start(self):
        self.running = True

    def pause(self):
        self.running = False

    def reset(self):
        self.running = False
        self.state = "work"
        self.current_cycle = 0
        self.time_left = self.work_time
    
    def skip(self):
        return self.next_state()

    def tick(self):
        if self.running and self.time_left > 0:
            self.time_left -= 1

        elif self.running and self.time_left == 0:
            return self.next_state()

    def next_state(self):
        if self.state == "work":
            self.current_cycle += 1

            if self.current_cycle % self.cycles == 0:
                self.state = "long_break"
                self.time_left = self.long_break
            else:
                self.state = "short_break"
                self.time_left = self.short_break

        else:
            self.state = "work"
            self.time_left = self.work_time

        return self.state  # importante!