import numpy as np

from transform import fft
from config import Config


class Processor:
    def __init__(self, signal):
        self._signal = np.frombuffer(signal, dtype=np.int16)
        pass

    def generate(self):
        return self
    
    def windowing(self):
        self._signal = self._signal * np.hanning(Config.CHUNK)
        return self
        
    def fourier_transform(self):
        self._signal = np.array(fft(self._signal.tolist())[:(Config.CHUNK // 2) + 1])
        return self
        
    def absolute(self):
        self._signal = np.abs(self._signal)
        return self
        
    def logscale(self):
        freqs = np.fft.rfftfreq(Config.CHUNK, 1 / Config.RATE)

        MIN_FREQ, MAX_FREQ = 20, Config.RATE // 2
        logspace = np.logspace(np.log10(MIN_FREQ), np.log10(MAX_FREQ), num=Config.HEIGHT)

        self._signal = 20 * np.log10(self._signal + 1e-5)
        self._signal = np.interp(logspace, freqs, self._signal)
        return self
    
    def result(self):
        return self._signal
