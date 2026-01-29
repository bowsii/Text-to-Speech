import sounddevice as sd 
import numpy as np
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

sample_rate=16000 #hertz
duration=5 #speaking duration
audio_file= "input.wav" 

model = WhisperModel("base",device="cpu",compute_type="int8")

def rec_audio():
    print("Recording... Speak now!!!")
    audio=sd.rec(
        int(duration * sample_rate),
        channels=1,
        samplerate=sample_rate,
        dtype=np.float32
    )
    sd.wait()
    audio=np.squeeze(audio)
    write(audio_file,sample_rate, audio)
    print("Recording Finished")

def speech_to_text():
    result = model.transcribe(
        audio_file,
        beam_size=1,#lower the beam size the hallucinations will be reduced
        language="en",
        vad_filter=False,
        temperature=0.0 #forcing the output to be deterministic
    )
    if isinstance(result,tuple):
        segments=result[0]
    else:
        segments=result
    texts=[]
    for segment in segments:
        if hasattr(segment,"text"):
            texts.append(segment.text)    
    
    return " ".join(texts).strip()


if __name__=="__main__":
    rec_audio()
    t=speech_to_text()
    print("So you are asking:",t)
