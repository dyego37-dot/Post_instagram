# Música de fundo dos Reels — desde 02/12/2026 usa as músicas reais da pasta musicas/
# (Pixabay, livres para o Instagram, escolhidas pelo Dyego). A versão antiga (música gerada
# por programa) ficou em musica_reels_antigo.py e NÃO deve mais ser usada.
#
# Uso (o mesmo de antes): python3 musica_reels.py DURACAO VIRADA TOM VARIACAO saida.wav
#   DURACAO  = segundos do vídeo
#   VIRADA   = segundo em que a história fica feliz (0 = só música animada).
#              Com VIRADA > 0: piano emocional até a virada e depois música animada.
#   TOM      = ignorado (mantido só para não quebrar os comandos antigos)
#   VARIACAO = número que escolhe a música animada (0, 1, 2...). Mude a cada Reel e anote no historico.md.
# Opcional: MUSICA=nome_do_arquivo.mp3 (variável de ambiente) força uma música da pasta.
import os, subprocess, sys

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "musicas")
ANIMADAS = [
    "atlasaudio-upbeat-corporate-617614.mp3",
    "sub_clair-upbeat-608947.mp3",
    "the_mountain-upbeat-upbeat-music-576592.mp3",
    "ikoliks_aj-upbeat-upbeat-music-628248.mp3",
    "atlasaudio-upbeat-613343.mp3",
    "lnplusmusic-funky-funky-music-611903.mp3",
    "atlasaudio-upbeat-electronic-617615.mp3",
    "kiravale-upbeat-593651.mp3",
    "poradovskyi-funk-funky-music-628015.mp3",
    "the_mountain-upbeat-upbeat-music-567445.mp3",
    "blesksound-fashion-upbeat-634256.mp3",
    "ikoliks_aj-upbeat-upbeat-music-638488.mp3",
    "viacheslavstarostin-upbeat-upbeat-music-627648.mp3",
    "alex-morgan-upbeat-591314.mp3",
]
TRISTES = ["nastelbom-emotional-piano-598096.mp3", "mixkit-silent-descent-614.mp3", "mixkit-piano-reflections-22.mp3"]
# calmas: para posts tranquilos (AutoZap clínica, nutricionista, psicóloga) — use com MUSICA=...
CALMAS = ["mixkit-skyline-601.mp3", "mixkit-piano-reflections-22.mp3"]

D = float(sys.argv[1]); TURN = float(sys.argv[2]); VAR = int(sys.argv[4]); OUT = sys.argv[5]
anim = os.environ.get("MUSICA") or ANIMADAS[VAR % len(ANIMADAS)]
a = os.path.join(PASTA, anim)
fim = max(0.5, D - 1.2)

if TURN > 0:
    TRISTE = TRISTES[VAR % len(TRISTES)]
    t = os.path.join(PASTA, TRISTE)
    # piano até a virada, troca suave (1,2 s) para a animada, fade no fim
    filtro = (f"[0:a]atrim=0:{TURN + 1.2},asetpts=PTS-STARTPTS,volume=0.9[a0];"
              f"[1:a]atrim=3:{3 + D},asetpts=PTS-STARTPTS[a1];"
              f"[a0][a1]acrossfade=d=1.2[m];[m]atrim=0:{D},afade=t=in:d=0.3,afade=t=out:st={fim}:d=1.2,volume=0.8[o]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", t, "-i", a, "-filter_complex", filtro, "-map", "[o]", "-ar", "44100", "-ac", "2", OUT]
else:
    # pula a introdução parada (3 s) e faz fade no fim
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-t", str(D), "-i", a,
           "-af", f"afade=t=in:d=0.3,afade=t=out:st={fim}:d=1.2,volume=0.8", "-ar", "44100", "-ac", "2", OUT]
subprocess.run(cmd, check=True)
print("musica:", anim if TURN <= 0 else TRISTES[VAR % len(TRISTES)] + " -> " + anim)
