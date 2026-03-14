# Speech to text 

import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

model = WhisperModel("base")

def record_audio(filename="speech.wav", duration=5, fs=16000):

    print("Speak now...")

    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    write(filename, fs, recording)

    return filename


def speech_to_text():

    audio_file = record_audio()

    segments, _ = model.transcribe(
        audio_file,
        language="hi"
    )

    text = ""

    for segment in segments:
        text += segment.text

    print("Recognized text:", text)

    return text

