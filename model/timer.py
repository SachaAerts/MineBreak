import time

class Timer:
    def __init__(self):
        self.start = 0
        self.end = 0

    def start_timer(self):
        self.start = time.monotonic()

    def stop_timer(self):
        self.end = time.monotonic()