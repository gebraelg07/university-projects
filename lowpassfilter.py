import numpy as np
from scipy import signal
import matplotlib.pyplot as plt

t = np.linspace(0, 1.0, 44100)

low_freq = np.sin(800 * np.pi * t)
high_freq_noise = 0.5 * np.sin(30000 * np.pi * t)
audio = low_freq + high_freq_noise

b = [0.5, 0.5]
a = [1.0]

filtered_audio = signal.lfilter(b, a, audio)

w, h = signal.freqz(b, a, worN=8000)
plt.plot(0.5 * 44100 * w / np.pi, np.abs(h), 'b')
plt.title("2-Point Moving Average Frequency Response")
plt.xlabel('Frequency (Hz)')
plt.ylabel('Gain')
plt.grid()
plt.show()