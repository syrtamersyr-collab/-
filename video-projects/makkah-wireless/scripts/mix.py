# Mix music + ambient + SFX cues into media/mix.wav, then mux onto the silent render with loudness normalisation.
import json, subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
cfg = json.load(open(root/(sys.argv[3] if len(sys.argv)>3 else 'sfx_cues.json'))); DUR = cfg['duration']
video, out = sys.argv[1], sys.argv[2]
mu, am = cfg['music'], cfg['ambient']
inputs = ['-i', str(root/mu['file']), '-i', str(root/am['file'])]
fo_st, fo_d = mu['fade_out']; st, fd = am['end_fade']
filt = [f"[0:a]atrim=start={mu['start_in_file']},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={mu['gain_db']}dB,"
        f"afade=t=in:d={mu['fade_in']},afade=t=out:st={fo_st}:d={fo_d},apad,atrim=0:{DUR}[mus]",
        f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{DUR},volume={am['gain_db']}dB,afade=t=out:st={st}:d={fd},apad,atrim=0:{DUR}[amb]"]
labels = ['[mus]', '[amb]']
for i, c in enumerate(cfg['cues'], start=2):
    inputs += ['-i', str(root/'media'/'sfx'/(c['file']+'.wav'))]
    start = max(0.0, c['t'] - c['offset']); trim = max(0.0, c['offset'] - c['t'])
    ms = int(round(start*1000))
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={trim},asetpts=PTS-STARTPTS,volume={c['gain_db']}dB,adelay={ms}|{ms}[c{i}]")
    labels.append(f'[c{i}]')
filt.append(''.join(labels)+f"amix=inputs={len(labels)}:normalize=0:duration=first,atrim=0:{DUR}[mix]")
mixwav = root/'media'/'mix.wav'
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(filt),'-map','[mix]','-ar','48000','-ac','2',str(mixwav)],check=True)
# two-pass loudnorm: -14 LUFS integrated (social), true peak -1.5 dBTP
r = subprocess.run(['ffmpeg','-hide_banner','-i',str(mixwav),'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}')+1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-i',video,'-i',str(mixwav),'-map','0:v','-map','1:a',
                '-c:v','libx264','-crf','18','-preset','slow','-pix_fmt','yuv420p','-profile:v','high','-r','30',
                '-af',ln+',aresample=48000','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',str(DUR),out],check=True)
print('mixed ->', out, 'pre-norm I', m['input_i'], 'TP', m['input_tp'])
