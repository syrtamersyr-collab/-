# Local, free music bed with MusicGen (facebook/musicgen-small from Hugging Face). Usage: make_music.py out.wav [seconds] [seed]
import sys, torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
out = sys.argv[1]; secs = float(sys.argv[2]) if len(sys.argv) > 2 else 30; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 11
torch.manual_seed(seed); torch.set_num_threads(4)
proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
prompt = ("energetic modern tech commercial music, 120 bpm, punchy tight drums, four on the floor kick, "
          "deep synth bass, bright plucked synth arpeggio, uplifting confident mood, clean professional mix, no vocals")
inp = proc(text=[prompt], padding=True, return_tensors="pt")
tok = int(secs * model.config.audio_encoder.frame_rate)
with torch.no_grad():
    audio = model.generate(**inp, do_sample=True, guidance_scale=3.5, max_new_tokens=tok)
sr = model.config.audio_encoder.sampling_rate
a = audio[0, 0].numpy().astype(np.float32); a = a / (np.abs(a).max() + 1e-9) * 0.89
sf.write(out, a, sr); print("wrote", out, len(a) / sr, "s @", sr)
