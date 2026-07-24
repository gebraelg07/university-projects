import threading
import numpy as np
import pyaudio
from scipy import signal

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

gains = {"bass": 1.0, "mid": 1.0, "treble": 1.0}

b_bass, a_bass = signal.butter(4, 250, btype="low", fs=RATE)
b_mid, a_mid = signal.butter(4, [250, 4000], btype="bandpass", fs=RATE)
b_treble, a_treble = signal.butter(4, 4000, btype="high", fs=RATE)


def audio_processing_thread():
    p = pyaudio.PyAudio()
    stream = p.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        output=True,
        frames_per_buffer=CHUNK
    )

    zi_bass = signal.lfilter_zi(b_bass, a_bass)
    zi_mid = signal.lfilter_zi(b_mid, a_mid)
    zi_treble = signal.lfilter_zi(b_treble, a_treble)

    print("🎙️ Audio engine running...")

    try:
        while True:
            data = stream.read(CHUNK, exception_on_overflow=False)
            audio = np.frombuffer(data, dtype=np.int16).astype(np.float64)

            f_bass, zi_bass = signal.lfilter(b_bass, a_bass, audio, zi=zi_bass)
            f_mid, zi_mid = signal.lfilter(b_mid, a_mid, audio, zi=zi_mid)
            f_treble, zi_treble = signal.lfilter(b_treble, a_treble, audio, zi=zi_treble)

            mixed = (
                (f_bass * gains["bass"]) + 
                (f_mid * gains["mid"]) + 
                (f_treble * gains["treble"])
            )

            mixed = np.clip(mixed, -32768, 32767)
            stream.write(np.int16(mixed).tobytes())

    except Exception as e:
        print(f"Error in audio loop: {e}")
    finally:
        stream.stop_stream()
        stream.close()
        p.terminate()


def start_audio_engine():
    t = threading.Thread(target=audio_processing_thread, daemon=True)
    t.start()