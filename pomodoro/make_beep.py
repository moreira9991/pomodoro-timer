import wave
import struct
import math

def create_beep(filename="beep.wav", freq=800.0, duration=0.3, volume=0.5, samplerate=44100):
    n_samples = int(samplerate * duration)
    wav_file = wave.open(filename, 'w')
    wav_file.setparams((1, 2, samplerate, n_samples, "NONE", "not compressed"))

    for i in range(n_samples):
        value = int(volume * 32767.0 * math.sin(2 * math.pi * freq * i / samplerate))
        data = struct.pack('<h', value)
        wav_file.writeframesraw(data)

    wav_file.close()
    print(f"Beep saved as {filename}")

create_beep("assets/beep.wav")
