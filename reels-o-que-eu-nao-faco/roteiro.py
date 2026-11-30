# Roteiro do Reels "O que eu não faço como terapeuta e oraculista".
# kind: intro | nao | invez | cta
# 'card' = texto grande na tela (*palavra* = destaque itálico dourado)
# 'fala' = narração (vira legenda)
CORTES = [
    dict(kind="intro", tag="", card="O que eu *não faço* como terapeuta e oraculista",
         fala="O que eu não faço como terapeuta e oraculista."),

    dict(kind="nao", n=1, tag="NÃO FAÇO", card="Previsão de *futuro*",
         fala="Eu não faço previsão de futuro."),
    dict(kind="invez", n=1, tag="AO INVÉS DISSO", card="Investigo o que *rege* o campo da pessoa",
         fala="Ao invés disso, eu investigo o que está regendo a pessoa, o campo dela, no momento."),

    dict(kind="nao", n=2, tag="NÃO FAÇO", card="Perguntas de *traição*",
         fala="Não respondo questões de relacionamento, tipo: ele me traiu, ela me traiu."),
    dict(kind="invez", n=2, tag="AO INVÉS DISSO", card="Verifico a *compatibilidade* energética do casal",
         fala="Ao invés disso, eu verifico se há compatibilidade energética entre o casal."),

    dict(kind="nao", n=3, tag="NÃO FAÇO", card="Sexo do *bebê*",
         fala="Não vejo sexo de bebê."),
    dict(kind="invez", n=3, tag="AO INVÉS DISSO", card="Recomendo *ultrassom* e pré-natal com o médico",
         fala="Ao invés disso, eu recomendo que a minha cliente faça um ultrassom e o pré-natal com o médico que a atende."),

    dict(kind="nao", n=4, tag="NÃO FAÇO", card="Verificar *gravidez*",
         fala="Não verifico se a pessoa está grávida."),
    dict(kind="invez", n=4, tag="AO INVÉS DISSO", card="Recomendo o *teste de gravidez*",
         fala="Ao invés disso, eu recomendo que ela faça um teste de gravidez."),

    dict(kind="nao", n=5, tag="NÃO FAÇO", card="Situações sobre *doenças*",
         fala="Não vejo situações sobre doenças. Eu não sou médica. Eu sou radiestesista, terapeuta e oraculista."),
    dict(kind="invez", n=5, tag="AO INVÉS DISSO", card="Recomendo procurar o *médico*",
         fala="Ao invés disso, eu recomendo que a pessoa vá ao médico."),

    dict(kind="nao", n=6, tag="NÃO FAÇO", card="Quando alguém vai *morrer*",
         fala="Não verifico se a pessoa vai morrer, nem quanto tempo de vida ela tem, porque eu não sou dona do destino de ninguém."),
    dict(kind="invez", n=6, tag="AO INVÉS DISSO", card="Vejo quais *energias* estão trazendo problemas de saúde",
         fala="Ao invés disso, eu vejo quais energias estão trazendo problemas de saúde para aquela pessoa."),

    # CTA padrão do projeto (CLAUDE.md): sempre direct, nunca "link na bio".
    dict(kind="cta", tag="", card="Me envie *CLAREZA* no direct",
         fala="Quer entender como eu trabalho? Me envie CLAREZA no direct e eu te mando o link para entender como funciona a sessão."),
]
