import sys, json, time, torch, torchaudio as ta
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_local("/home/claude/cbm", "cpu")
# tarefas: lista de {out, text, ref (ou null = voz padrão), exag, cfg, temp, seed}
for t in json.load(open(sys.argv[1])):
    t0 = time.time()
    torch.manual_seed(t.get("seed", 1))
    w = m.generate(t["text"], language_id="pt", audio_prompt_path=t.get("ref"),
                   exaggeration=t.get("exag", 0.5), cfg_weight=t.get("cfg", 0.5), temperature=t.get("temp", 0.8))
    ta.save(t["out"], w, m.sr)
    print("feito", t["out"], round(time.time() - t0), flush=True)
