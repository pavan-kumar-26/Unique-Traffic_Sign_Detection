import threading, queue, time
import pyttsx3

class SpeechEngine:
    def __init__(self, rate: int = 175):
        self.q = queue.Queue()
        self.th = threading.Thread(target=self._run, daemon=True)
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', rate)
        self.th.start()

    def say(self, text: str):
        if text:
            self.q.put(str(text))

    def _run(self):
        while True:
            text = self.q.get()
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception:
                pass
            finally:
                time.sleep(0.05)
