import tkinter as tk
from tkinter import ttk


from audio_engine import gains, start_audio_engine


def update_bass(val):
    gains["bass"] = float(val)

def update_mid(val):
    gains["mid"] = float(val)

def update_treble(val):
    gains["treble"] = float(val)



root = tk.Tk()
root.title("EE Real-Time Audio Equalizer")
root.geometry("350x280")


title_label = tk.Label(root, text="3-Band DSP Equalizer", font=("Arial", 12, "bold"))
title_label.pack(pady=15)


tk.Label(root, text="Bass (Low-Pass < 250Hz)").pack()
bass_slider = ttk.Scale(
    root, from_=0.0, to=3.0, value=1.0, 
    orient="horizontal", command=update_bass
)
bass_slider.pack(fill="x", padx=40, pady=5)


tk.Label(root, text="Mids (Band-Pass 250Hz - 4kHz)").pack()
mid_slider = ttk.Scale(
    root, from_=0.0, to=3.0, value=1.0, 
    orient="horizontal", command=update_mid
)
mid_slider.pack(fill="x", padx=40, pady=5)


tk.Label(root, text="Treble (High-Pass > 4kHz)").pack()
treble_slider = ttk.Scale(
    root, from_=0.0, to=3.0, value=1.0, 
    orient="horizontal", command=update_treble
)
treble_slider.pack(fill="x", padx=40, pady=5)



if __name__ == "__main__":
    #
    start_audio_engine()
    
    
    root.mainloop()