import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
P = "Costura, colcha, retalho, remendo, carretel, a Lia, sortear, colchetes, arroba, ChatGPT, Claude, Hoje, Criar, Ideias, Aprender, Perfil, Caderno."
for n in sys.argv[1:]:
    wf = wave.open(f"/home/user/costura/audio/{n}.wav"); a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, vad_filter=True, initial_prompt=P)
    w = [{"w": x.word.strip(), "s": round(x.start,2), "e": round(x.end,2)} for s in segs for x in s.words]
    json.dump(w, open(f"/home/user/costura/trans/{n}.json","w"), ensure_ascii=False); print("ok", n, len(w), flush=True)
