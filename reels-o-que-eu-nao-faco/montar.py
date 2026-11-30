#!/usr/bin/env python3
"""Monta o Reels 1080x1920 com cortes, legendas e narração.

  python3 montar.py                       -> usa a voz-guia provisória
  python3 montar.py --audio narracao.mp3  -> usa o áudio real da Faby; os cortes
                                             são redistribuídos pela duração do áudio
"""
import argparse, os, re, subprocess, shutil, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from roteiro import CORTES

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "saida"); TMP = os.path.join(AQUI, "_tmp")
W, H = 1080, 1920
PRETO, MARFIM, OURO, OURO_ESC = (14, 10, 9), (242, 232, 213), (176, 141, 87), (138, 106, 58)
F = lambda n, s: ImageFont.truetype(os.path.join(AQUI, "fonts", n), s)
SERIF, SERIF_I = "cormorant-garamond-600-normal.ttf", "cormorant-garamond-600-italic.ttf"
SANS, SANS_L = "jost-400-normal.ttf", "jost-300-normal.ttf"
FOTO = os.path.join(AQUI, "..", "carrossel-radiestesia", "assets", "faby_cutout.png")


def fundo(claro):
    cor, brilho = (MARFIM, (255, 250, 240)) if claro else (PRETO, (70, 49, 22))
    glow = Image.new("RGB", (W, H), cor)
    ImageDraw.Draw(glow).ellipse((-150, 350, W + 150, 1450), fill=brilho)
    glow = glow.filter(ImageFilter.GaussianBlur(280))
    vinheta = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vinheta).ellipse((-300, -200, W + 300, H + 200), fill=255)
    vinheta = vinheta.filter(ImageFilter.GaussianBlur(260))
    borda = Image.new("RGB", (W, H), (222, 206, 172) if claro else (6, 4, 3))
    return Image.composite(glow, borda, vinheta)


def partes(texto):
    """'Previsão de *futuro*' -> [(palavra, destaque)]"""
    out = []
    for i, trecho in enumerate(re.split(r"\*", texto)):
        for w in trecho.split():
            out.append((w, i % 2 == 1))
    return out


def quebra(d, palavras, tam, largura):
    fn, fi = F(SERIF, tam), F(SERIF_I, tam)
    linhas, atual, w_atual = [], [], 0
    esp = d.textlength(" ", font=fn)
    for w, dest in palavras:
        f = fi if dest else fn
        lw = d.textlength(w, font=f)
        if atual and w_atual + esp + lw > largura:
            linhas.append((atual, w_atual)); atual, w_atual = [], 0
        w_atual += (esp if atual else 0) + lw
        atual.append((w, dest, lw))
    linhas.append((atual, w_atual))
    return linhas, fn, fi, esp


def desenha_card(img, corte, claro, idx, total):
    d = ImageDraw.Draw(img)
    tinta, ouro = (PRETO, OURO_ESC) if claro else (MARFIM, OURO)
    k = corte["kind"]
    if k in ("intro", "cta"):
        foto = Image.open(FOTO).convert("RGBA")
        foto = foto.crop((330, 0, 1173, 668)).resize((W, int(W * 668 / 843)))
        img.paste(Image.new("RGB", (W, H), PRETO))
        fade = Image.new("L", foto.size, 255)
        fh = 420
        fade.paste(Image.linear_gradient("L").rotate(180).resize((foto.width, fh)), (0, foto.height - fh))
        alpha = Image.composite(fade, Image.new("L", foto.size, 0), foto.split()[3])
        img.paste(foto.convert("RGB"), (0, 90), alpha)
        d = ImageDraw.Draw(img)
        y0 = 90 + foto.height + 10
        tam = 112 if k == "intro" else 104
        palavras = partes(corte["card"])
        linhas, fn, fi, esp = quebra(d, palavras, tam, W - 180)
        y = y0
        for ln, lw in linhas:
            x = (W - lw) / 2
            for w, dest, wl in ln:
                d.text((x, y), w, font=fi if dest else fn, fill=OURO if dest else MARFIM)
                x += wl + esp
            y += int(tam * 1.0)
        if k == "cta":
            d.text((W / 2, y + 40), "e eu te mando o link da Sessão de Clareza", font=F(SANS_L, 38),
                   fill=MARFIM, anchor="ma")
        else:
            d.text((W / 2, y + 40), "TERAPEUTA · ORACULISTA · RADIESTESISTA", font=F(SANS_L, 30),
                   fill=OURO, anchor="ma")
        return
    # nao / invez
    d.text((90, 130), f"{corte['n']:02d} / 06", font=F(SANS_L, 34), fill=ouro)
    d.line((90, 190, W - 90, 190), fill=ouro, width=1)
    # espaçamento de letras na tag
    tag, x = corte["tag"], 90
    for ch in tag:
        d.text((x, 560), ch, font=F(SANS, 40), fill=ouro)
        x += d.textlength(ch, font=F(SANS, 40)) + 9
    d.line((90, 630, 250, 630), fill=ouro, width=2)
    palavras = partes(corte["card"])
    tam = 150
    while True:
        linhas, fn, fi, esp = quebra(d, palavras, tam, W - 180)
        if len(linhas) <= 4 or tam < 80: break
        tam -= 8
    y = 690
    for ln, lw in linhas:
        x = 90
        for w, dest, wl in ln:
            d.text((x, y), w, font=fi if dest else fn, fill=ouro if dest else tinta)
            x += wl + esp
        y += int(tam * 1.02)


def ass_tempo(s):
    h, m = int(s // 3600), int(s % 3600 // 60)
    return f"{h}:{m:02d}:{s % 60:05.2f}"


def chunks(fala, maxp=3):
    pal = fala.split()
    out, atual = [], []
    for w in pal:
        atual.append(w)
        if len(atual) >= maxp or re.search(r"[.,:?!]$", w):
            out.append(atual); atual = []
    if atual: out.append(atual)
    # junta sobras de 1 palavra
    fin = []
    for c in out:
        if fin and len(c) == 1 and len(fin[-1]) < maxp + 1 and not re.search(r"[.?!]$", fin[-1][-1]):
            fin[-1] += c
        else:
            fin.append(c)
    return [" ".join(c) for c in fin]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio"); ap.add_argument("--saida", default="reels_o_que_eu_nao_faco.mp4")
    a = ap.parse_args()
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP); os.makedirs(OUT, exist_ok=True)

    # 1) durações e áudio
    GAP = 0.45
    if a.audio:
        total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                               "-of", "csv=p=0", a.audio]).decode())
        pesos = [len(c["fala"]) + 12 for c in CORTES]
        durs = [total * p / sum(pesos) for p in pesos]
        audio = a.audio
    else:
        from voz_guia import falar
        durs, wavs = [], []
        for i, c in enumerate(CORTES):
            p = os.path.join(TMP, f"v{i:02d}.wav"); dur = falar(c["fala"], p)
            durs.append(dur + GAP); wavs.append(p)
        lista = os.path.join(TMP, "audio.txt")
        with open(lista, "w") as f:
            for i, p in enumerate(wavs):
                f.write(f"file '{p}'\n")
                sil = os.path.join(TMP, f"s{i}.wav")
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                                f"anullsrc=r=22050:cl=mono", "-t", str(GAP), sil], check=True)
                f.write(f"file '{sil}'\n")
        audio = os.path.join(TMP, "narracao_guia.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                        "-ar", "44100", audio], check=True)

    # 2) imagens dos cortes + clipes com zoom lento
    clips, ass_ev, t = [], [], 0.0
    for i, (c, dur) in enumerate(zip(CORTES, durs)):
        claro = c["kind"] == "invez"
        img = fundo(claro); desenha_card(img, c, claro, i, len(CORTES))
        png = os.path.join(TMP, f"c{i:02d}.png"); img.save(png)
        mp4 = os.path.join(TMP, f"c{i:02d}.mp4"); frames = max(2, round(dur * 30))
        ze = "min(zoom+0.00035,1.06)" if i % 2 == 0 else "if(eq(on,0),1.06,max(zoom-0.00035,1.0))"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-vf",
                        f"scale=2160:3840,zoompan=z='{ze}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps=30",
                        "-frames:v", str(frames), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
                        "-preset", "veryfast", mp4], check=True)
        clips.append(mp4)
        # legendas: distribui pelo tamanho do texto dentro da fala (sem o respiro final)
        fala_dur = dur - (GAP if not a.audio else 0.0)
        cs = chunks(c["fala"]); tot = sum(len(x) + 4 for x in cs); tt = t + 0.05
        estilo = "Claro" if claro else "Escuro"
        for x in cs:
            d_x = fala_dur * (len(x) + 4) / tot
            ass_ev.append(f"Dialogue: 0,{ass_tempo(tt)},{ass_tempo(tt + d_x)},{estilo},,0,0,0,,{x}")
            tt += d_x
        t += dur

    # 3) legenda ASS (Jost, centralizada no terço inferior)
    ass = os.path.join(TMP, "legenda.ass")
    with open(ass, "w", encoding="utf-8") as f:
        f.write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Escuro,Jost,78,&H00D5E8F2,&H00D5E8F2,&H00090A0E,&H00090A0E,0,0,0,0,100,100,0,0,1,3,0,2,90,90,300,1
Style: Claro,Jost,78,&H0009090E,&H0009090E,&H00D5E8F2,&H00D5E8F2,0,0,0,0,100,100,0,0,1,0,0,2,90,90,300,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
""" + "\n".join(ass_ev) + "\n")

    # 4) junta tudo
    lista = os.path.join(TMP, "clips.txt")
    with open(lista, "w") as f:
        for m in clips: f.write(f"file '{m}'\n")
    final = os.path.join(OUT, a.saida)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                    "-i", audio, "-vf", f"subtitles={ass}:fontsdir={os.path.join(AQUI, 'fonts')}",
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                    "-shortest", final], check=True)
    # legenda solta (.srt-like em ASS) para reaproveitar
    shutil.copy(ass, os.path.join(OUT, "legenda.ass"))
    print("OK", final, f"{t:.1f}s")


if __name__ == "__main__":
    main()
