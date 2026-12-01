import sys, os, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.subtitle-tools'))
os.environ['HF_HUB_DISABLE_XET'] = '1'
from faster_whisper import WhisperModel
import av
src = r'C:/Users/User/Downloads/Main Edit (1).mp4'
out = Path(__file__).parent
with av.open(src) as c:
    s = c.streams.video[0]
    meta = dict(width=s.width, height=s.height, duration=float(c.duration/av.time_base), fps=float(s.average_rate))
print(json.dumps(meta), flush=True)
(out/'metadata.json').write_text(json.dumps(meta))
model = WhisperModel('small', device='cpu', compute_type='int8', download_root=str(ROOT/'.subtitle-tools/models'))
segments, info = model.transcribe(src, beam_size=5, word_timestamps=True, vad_filter=True)
print('Language:', info.language, info.language_probability, flush=True)
result=[]
for s in segments:
    d=dict(start=s.start,end=s.end,text=s.text,words=[dict(start=w.start,end=w.end,word=w.word,probability=w.probability) for w in s.words])
    result.append(d)
    print(json.dumps(d,ensure_ascii=True), flush=True)
(out/'transcript.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
