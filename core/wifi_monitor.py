import threading
import time
from kivy.clock import Clock

class WiFiMonitor:
    def __init__(self, login_callback, get_enabled):
        self.login_callback = login_callback
        self.get_enabled = get_enabled
        self.running = False
        self.thread = None

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self.running = True
        self.thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False

    def _monitor_loop(self):
        while self.running:
            if self.get_enabled():
                # In real implementation, check WiFi state via plyer or native android
                # For now, simplified trigger
                Clock.schedule_once(lambda dt: self.login_callback(), 0)
            time.sleep(5)
