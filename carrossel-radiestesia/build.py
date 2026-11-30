# Gera os 10 slides (HTML) do carrossel. Renderizar com: node render.js
import os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "slides")

IVORY, INK, GOLD, GOLD_D, BLACK = "#F4EDE0", "#1B1613", "#B8975A", "#8F6F36", "#14110F"

CSS = """
@font-face{font-family:'Cormorant';font-weight:600;font-style:normal;src:url(../fonts/cormorant-garamond-latin-600-normal.woff2)}
@font-face{font-family:'Cormorant';font-weight:500;font-style:normal;src:url(../fonts/cormorant-garamond-latin-500-normal.woff2)}
@font-face{font-family:'Cormorant';font-weight:500;font-style:italic;src:url(../fonts/cormorant-garamond-latin-500-italic.woff2)}
@font-face{font-family:'Cormorant';font-weight:600;font-style:italic;src:url(../fonts/cormorant-garamond-latin-600-italic.woff2)}
@font-face{font-family:'Jost';font-weight:300;src:url(../fonts/jost-latin-300-normal.woff2)}
@font-face{font-family:'Jost';font-weight:400;src:url(../fonts/jost-latin-400-normal.woff2)}
@font-face{font-family:'Jost';font-weight:500;src:url(../fonts/jost-latin-500-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Jost',sans-serif}
.ivory{background:%(ivory)s;color:%(ink)s}
.dark{background:radial-gradient(ellipse at 50%% 30%%,#201a16 0%%,%(black)s 70%%);color:%(ivory)s}
.meta{position:absolute;left:96px;right:96px;top:72px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.28em;font-weight:400;text-transform:uppercase}
.ivory .meta{color:%(gold_d)s}.dark .meta{color:%(gold)s}
.foot{position:absolute;left:96px;right:96px;bottom:64px;display:flex;align-items:center;gap:22px;font-size:22px;letter-spacing:.26em;text-transform:uppercase}
.foot i{flex:1;height:1px;background:currentColor;opacity:.35}
.ivory .foot{color:%(gold_d)s}.dark .foot{color:%(gold)s}
h1,h2{font-family:'Cormorant',serif;font-weight:600;line-height:1.02;letter-spacing:-.01em}
h2{font-size:104px}
em{font-style:italic;font-weight:500}
.ivory em{color:%(gold_d)s}.dark em{color:%(gold)s}
.sup{font-weight:300;font-size:40px;line-height:1.42}
.abs{position:absolute}
.gold{color:%(gold)s}
svg{position:absolute;overflow:visible}
""" % dict(ivory=IVORY, ink=INK, gold=GOLD, gold_d=GOLD_D, black=BLACK)


def pend(x, top, length, color=GOLD, angle=0, size=1.0):
    # fio fino + peso em gota; origem no topo (x, top)
    w = 44 * size
    h = 92 * size
    return f"""<svg style="left:{x}px;top:{top}px;width:2px;height:{length + h}px;transform-origin:50% 0;transform:rotate({angle}deg)" viewBox="0 0 2 {length + h}">
<line x1="1" y1="0" x2="1" y2="{length}" stroke="{color}" stroke-width="1.6"/>
<circle cx="1" cy="{length}" r="{5*size}" fill="none" stroke="{color}" stroke-width="1.6"/>
<path d="M1 {length + 5*size} L{1+w/2} {length + h*0.42} L1 {length + h} L{1-w/2} {length + h*0.42} Z" fill="{color}" opacity=".95"/>
</svg>"""


def page(n, theme, body, label="", last=False):
    meta = f'<div class="meta"><span>{n:02d} / 10</span><span>{label}</span></div>'
    foot = '' if last else '<div class="foot"><span>Deslize</span><i></i><span>→</span></div>'
    html = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="s {theme}">{meta}{body}{foot}</div></body></html>"""
    with open(os.path.join(OUT, f"slide_{n:02d}.html"), "w", encoding="utf-8") as f:
        f.write(html)


# 1 — CAPA
page(1, "ivory", f"""
<img class="abs" src="../assets/cover_foto2.png" style="left:0;top:0;width:1080px">
<div class="abs" style="left:96px;right:96px;top:742px">
  <div style="font-size:24px;letter-spacing:.3em;color:{GOLD_D};text-transform:uppercase;margin-bottom:24px">Radiestesia · Pêndulo</div>
  <h1 style="font-size:112px;line-height:.98">Como um pêndulo consegue <em>se mover?</em></h1>
  <div class="sup" style="margin-top:30px;font-size:38px;color:#4a3f36">Deslize e entenda, sem mistério.</div>
</div>""", "")

# 2 — QUEBRA
page(2, "dark", f"""
{pend(540, 0, 430)}
<div class="abs" style="left:96px;right:96px;top:700px;text-align:center">
  <h2 style="font-size:96px">Primeiro: o pêndulo <em>não sabe de nada.</em></h2>
  <p class="sup" style="margin:38px auto 0;max-width:760px;color:#d9cfc0">Ele não pensa, não escolhe e não decide respostas. É só um fio e um peso.</p>
</div>""", "A primeira surpresa")

# 3 — QUEM MOVE
page(3, "ivory", f"""
<div class="abs" style="left:96px;right:96px;top:150px">
  <h2 style="font-size:96px">Quem o move é <em>quem o segura.</em></h2>
  <p class="sup" style="margin-top:30px;font-size:36px;max-width:820px;color:#3b322b">A mão faz microssinais involuntários, sem você perceber. A psicologia chama isso de <b style="font-weight:500">resposta ideomotora</b>.</p>
</div>
<img class="abs" src="../assets/faby_hand.png" style="left:0;top:560px;width:884px;-webkit-mask-image:linear-gradient(to right,#000 88%,transparent 100%);mask-image:linear-gradient(to right,#000 88%,transparent 100%)">
""", "Quem move?")

# 4 — O QUE ACONTECE NO CORPO
steps = [("01", "Você percebe", "a pergunta, o tema, uma sensação"),
         ("02", "O sistema nervoso processa", "mais rápido que a razão"),
         ("03", "Os músculos fazem impulsos mínimos", "sem você decidir"),
         ("04", "O pêndulo amplia", "e deixa o movimento visível")]
rows = "".join(f"""<div style="display:flex;gap:36px;align-items:baseline;padding:24px 0;border-top:1px solid rgba(184,151,90,.35)">
<span style="font-family:'Cormorant',serif;font-size:58px;color:{GOLD};width:84px">{a}</span>
<div><div style="font-family:'Cormorant',serif;font-weight:600;font-size:56px;line-height:1.05">{b}</div>
<div style="font-weight:300;font-size:30px;color:#cfc4b4;margin-top:8px">{c}</div></div></div>""" for a, b, c in steps)
page(4, "dark", f"""
<div class="abs" style="left:96px;right:96px;top:150px">
  <h2 style="font-size:80px">O caminho é mais simples <em>do que parece.</em></h2>
  <div style="margin-top:36px">{rows}</div>
  <p style="margin-top:30px;font-family:'Cormorant',serif;font-style:italic;font-size:42px;color:{GOLD}">Ele não cria o movimento. Só o torna visível.</p>
</div>""", "No corpo")

# 5 — E A INFORMAÇÃO?
page(5, "ivory", f"""
<div class="abs" style="left:96px;right:96px;top:260px">
  <h2 style="font-size:92px">E a informação que a sessão <em>investiga?</em></h2>
  <p class="sup" style="margin-top:40px;font-size:38px;color:#3b322b">Na radiestesia terapêutica, o pêndulo ajuda a investigar temas: o que pesa, o que está travado, onde olhar com mais atenção.</p>
  <div style="margin-top:56px;border:1.5px solid {GOLD};padding:44px 46px">
    <p style="font-family:'Cormorant',serif;font-weight:600;font-size:50px;line-height:1.14">Isso é uma leitura radiestésica: uma forma de interpretar e refletir.</p>
    <p style="margin-top:20px;font-weight:300;font-size:34px;line-height:1.35;color:#4a3f36">Não é comprovação científica de que energia esteja sendo detectada.</p>
  </div>
</div>""", "Com honestidade")

# 6 — NÃO FAZ TUDO SOZINHO
page(6, "dark", f"""
{pend(930, 0, 560, GOLD, 0, 0.8)}
<div class="abs" style="left:96px;width:700px;top:470px">
  <h2 style="font-size:100px">Um violão sozinho <em>não toca música.</em></h2>
  <p class="sup" style="margin-top:40px;color:#d9cfc0">O pêndulo também não. Sem a atenção e o discernimento de quem conduz, é só um objeto balançando.</p>
</div>""", "Ele não faz tudo sozinho")

# 7 — PRESENÇA
items = "".join(f'<div style="padding:20px 0;border-top:1px solid rgba(143,111,54,.35);font-family:\'Cormorant\',serif;font-size:54px;font-weight:500">{t}</div>' for t in
                ["Ansiedade", "Expectativa de ouvir “sim”", "Julgamento", "Pressa em interpretar"])
page(7, "ivory", f"""
<div class="abs" style="left:96px;right:96px;top:240px">
  <h2 style="font-size:90px">Uma mão ansiosa lê diferente de <em>uma mão presente.</em></h2>
  <div style="margin-top:54px;border-bottom:1px solid rgba(143,111,54,.35)">{items}</div>
  <p class="sup" style="margin-top:44px;font-size:36px;color:#3b322b">Tudo isso muda como a mão segura e como a resposta é entendida. Por isso, antes de começar, eu respiro e deixo as expectativas de lado.</p>
</div>""", "Por que a presença importa")

# 8 — O QUE MUDA PARA VOCÊ
page(8, "dark", f"""
<div class="abs" style="left:96px;right:96px;top:330px">
  <h2 style="font-size:96px">Na sessão, o pêndulo não entrega <em>verdades absolutas.</em></h2>
  <p class="sup" style="margin-top:44px;max-width:800px;color:#d9cfc0">Ele não revela destino nem decide por você. É um recurso para investigar e refletir.</p>
  <div style="width:90px;height:1.5px;background:{GOLD};margin:56px 0 30px"></div>
  <p style="font-family:'Cormorant',serif;font-weight:600;font-size:64px;line-height:1.08;color:{GOLD}">Quem dá sentido ao que aparece é você.</p>
</div>""", "O que muda para você")

# 9 — ESPELHO
page(9, "ivory", f"""
<svg style="left:690px;top:130px;width:300px;height:520px" viewBox="0 0 300 520"><ellipse cx="150" cy="260" rx="132" ry="240" fill="none" stroke="{GOLD}" stroke-width="2"/><ellipse cx="150" cy="260" rx="116" ry="224" fill="none" stroke="{GOLD}" stroke-width="1" opacity=".55"/></svg>
{pend(840, 170, 230, GOLD_D, 0, 0.9)}
<div class="abs" style="left:96px;width:600px;top:700px">
  <h2 style="font-size:96px">O pêndulo é um <em>espelho em movimento.</em></h2>
</div>
<p class="sup abs" style="left:96px;right:96px;top:1040px;font-size:36px;color:#3b322b">Ele reflete o que você já carrega. O que fazer com isso continua sendo escolha sua.</p>
<p class="abs" style="left:96px;right:96px;top:1146px;font-family:'Cormorant',serif;font-style:italic;font-size:44px;color:{GOLD_D}">Nenhum instrumento substitui a sua autonomia.</p>
""".replace('class="abs" style="left:96px;width:600px;top:700px"', 'class="abs" style="left:96px;width:640px;top:640px"'), "Uma nova forma de olhar")

# 10 — CTA
page(10, "dark", f"""
<img class="abs" src="../assets/faby_cutout.png" style="left:-60px;top:110px;width:1200px">
<div class="abs" style="left:96px;right:96px;top:790px">
  <h2 style="font-size:70px;line-height:1.05">Agora que você entende melhor como funciona…</h2>
  <p class="sup" style="margin-top:26px;font-size:36px;line-height:1.38;color:#d9cfc0">talvez queira descobrir o que uma sessão de radiestesia pode investigar sobre o momento que você está vivendo.</p>
  <div style="margin-top:40px;border:1.5px solid {GOLD};padding:26px 40px;color:{GOLD}">
    <div style="font-size:24px;letter-spacing:.2em;text-transform:uppercase;opacity:.85">Sessão de Clareza</div>
    <div style="margin-top:10px;font-family:'Cormorant',serif;font-size:50px;color:#F4EDE0;line-height:1.1">Me envie <em style="color:{GOLD}">CLAREZA</em> no direct</div>
    <div style="margin-top:8px;font-weight:300;font-size:28px;color:#cfc4b4">e eu te mando o link para entender como funciona a sessão.</div>
  </div>
</div>""", "Faby Oliveira", last=True)
