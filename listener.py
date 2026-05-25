from datetime import datetime
import queue

import pyaudio

class Listener:
    def __init__(self, rate, chunk, buffer):
        self._rate = rate
        self._chunk = chunk

        self._buffer = buffer
        self._is_closed = True

    def config(self):
        self._interface = pyaudio.PyAudio()

        self._stream = self._interface.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self._rate,
            input=True,
            frames_per_buffer=self._chunk,
            stream_callback=self.callback
        )

        self._is_closed = False

    def callback(self, in_data, frame_count, time_info, status_flags):
        time = datetime.now().strftime('%H:%M:%S')
        
        self._buffer.put((time, in_data))
        return (None, pyaudio.paContinue)
    
    def __del__(self):
        self._stream.stop_stream()
        self._stream.close()

        self.closed = True

        self._buffer.put(None)
        self._interface.terminate()

    def get(self):
        chunk = self._buffer.get()

        if chunk is None: return
        data = [chunk]

        while True:
            try:
                chunk = self._buffer.get(block=False)
                if chunk is None: return
                data.append(chunk)
            except queue.Empty:
                break

        return data
    
    def is_active(self):
        return self._stream.is_active()
