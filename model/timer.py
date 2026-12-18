import time

class Timer:
    def __init__(self):
        self.start_timer = 0
        self.start_break_duration = 0
        self.break_duration = 0
        self.is_paused = False
        self.is_finished = False

    def start(self):
        self.start_timer = time.monotonic()

    def stop(self):
        self.is_finished = True

    def pause(self):
        if self.is_paused: return

        self.start_break_duration = time.monotonic()
        self.is_paused = True

    def restart(self):
        if not self.is_paused: return

        self.break_duration += time.monotonic() - self.start_break_duration
        self.is_paused = False

    def elapsed(self):
        if self.is_paused:
            now = self.start_break_duration
        else:
            now = time.monotonic()

        total_seconds = int((now - self.start_timer) - self.break_duration)
        minutes, seconds = divmod(total_seconds, 60)
        return f"{minutes:02}:{seconds:02}"