# Mix ambient + SFX cues into media/mix.wav, then mux onto the silent render with loudness normalisation.
import json, subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
cfg = json.load(open(root/'sfx_cues.json')); DUR = 24.0
video, out = sys.argv[1], sys.argv[2]
inputs = ['-i', str(root/cfg['ambient']['file'])]; filt = []
st, fd = cfg['ambient']['end_fade']
filt.append(f"[0:a]atrim=0:{DUR},volume={cfg['ambient']['gain_db']}dB,afade=t=out:st={st}:d={fd}[amb]")
labels = ['[amb]']
for i, c in enumerate(cfg['cues'], start=1):
    inputs += ['-i', str(root/'media'/'sfx'/(c['file']+'.wav'))]
    start = max(0.0, c['t'] - c['offset']); trim = max(0.0, c['offset'] - c['t'])
    ms = int(round(start*1000))
    filt.append(f"[{i}:a]atrim=start={trim},asetpts=PTS-STARTPTS,volume={c['gain_db']}dB,adelay={ms}|{ms}[c{i}]")
    labels.append(f'[c{i}]')
filt.append(''.join(labels)+f"amix=inputs={len(labels)}:normalize=0:duration=first,atrim=0:{DUR}[mix]")
mixwav = root/'media'/'mix.wav'
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(filt),'-map','[mix]','-ar','48000','-ac','2',str(mixwav)],check=True)
# two-pass loudnorm: target -16 LUFS integrated, -1.5 dBTP (SFX-led piece, no speech)
r = subprocess.run(['ffmpeg','-hide_banner','-i',str(mixwav),'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}')+1])
ln = f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-i',video,'-i',str(mixwav),'-map','0:v','-map','1:a','-c:v','copy','-af',ln+',aresample=48000',
                '-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',out],check=True)
print('mixed ->', out, 'pre-norm I', m['input_i'])
