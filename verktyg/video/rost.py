"""Läser in repliker med svensk AI-röst (Piper, sv-se-nst-medium). python3 rost.py modell.onnx utmapp [längd]"""
import sys, wave, subprocess, os
from piper_tts import PiperVoice, SynthesisConfig
N = "[[ narkˈoːtɪka ]]"
REPLIKER = [f"Svampen i din skog blev {N} först [[ nˌɪtɔnhɵndranˌɪtɪˈɧʉː ]].",
 "Då hamnade [[ tˈɔpslɛːtɧˌiːvlɪŋən ]] på [[ narkˈoːtɪkalˌɪstan ]].",
 "Året innan fick Giftinformationscentralen [[ ɕˌʉːɡʊˈeːn ]] frågor om magiska svampar.",
 "Året efter var de [[ nˌɪtɪˈsɛks ]].",
 "Bara fyra av [[ ɕˌʉːɡʊˈeːn ]] hade plockat själva.",
 "De flesta hade köpt på nätet.",
 "Hade kunskap hjälpt mer än ett förbud?"]
if __name__ == "__main__":
    r = PiperVoice.load(sys.argv[1]); ut = sys.argv[2]; os.makedirs(ut, exist_ok=True); l = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    for i, t in enumerate(REPLIKER):
        f = f"{ut}/{i+1}.wav"
        with wave.open(f, "wb") as w: r.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=l, noise_scale=.6, noise_w_scale=.75))
        with wave.open(f) as w: print(i + 1, w.getframerate(), round(w.getnframes() / w.getframerate(), 2), "s")
        print("  ", " ".join("".join(x) for x in r.phonemize(t)))
