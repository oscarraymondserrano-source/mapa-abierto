"""V106-V107 · Personajes secundarios con capturas oficiales (los personajes rinden 950–1.060 visualizaciones).
Datos de las fichas oficiales de rockstargames.com/VI, recogidos también por Vandal y Gamereactor.
V106 Raul Bautista: atracador de bancos veterano que siempre busca talento dispuesto a arriesgar por las mayores
  recompensas.
V107 Brian Heder y Cal Hampton: Brian, traficante de la época dorada del contrabando en los Cayos, mueve mercancía desde su
  astillero con su tercera esposa, Lori, y deja a Jason vivir gratis a cambio de ayuda con las extorsiones; Cal, amigo de
  Jason y socio de Brian, prefiere quedarse en casa escuchando las comunicaciones de la Guardia Costera e investigando
  cosas sospechosas en internet. La voz de Brian (rumor) NO se menciona."""
from content.common import S
from content.shorts3 import mk

P = "People/"
PIE = "\n\nImágenes: © Rockstar Games (capturas oficiales de su web de descargas), con fines informativos. La voz está generada con IA. Mapa Abierto es un canal no oficial."


def F(rel, texto, rotulo, fx=0.5, items=None, sfx=None):
    s = S("GRAFICO", texto, rotulo=rotulo, items=items or [], **({"sfx": sfx} if sfx else {}))
    return dict(s, foto="x_GTAVI_Screenshots/" + rel, fx=fx)


def oficial(v, fuentes):
    v["seo"]["descripcion"] = v["seo"]["descripcion"].split("\n\nVídeo realizado")[0] + "\n\nFuentes: " + fuentes + PIE
    v["oficial"] = True
    return v


V106 = oficial(mk("V106", "Raul_Bautista", "PERSONAJES", "¿Quién es Raul Bautista?",
    ["¿Quién es Raul Bautista en GTA 6?", "Raul Bautista, el atracador de GTA 6", "GTA 6: así es Raul Bautista", "El ladrón de bancos de GTA 6", "Raul Bautista: lo que dice Rockstar"],
    [F(P+"Raul Bautista/Raul_Bautista_01.jpg", "Este es Raul Bautista, uno de los personajes de GTA 6. Esto es lo que cuenta Rockstar de él.", "RAUL BAUTISTA", 0.45, sfx="Golpe"),
     F(P+"Raul Bautista/Raul_Bautista_02.jpg", "Es un atracador de bancos con mucha experiencia.", "ATRACADOR VETERANO"),
     F(P+"Raul Bautista/Raul_Bautista_03.jpg", "Y siempre está buscando talento: gente dispuesta a arriesgarse para conseguir los mayores botines.", "BUSCA TALENTO", items=["Más riesgo", "Más botín"]),
     F(P+"Raul Bautista/Raul_Bautista_04.jpg", "¿Te fiarías de él para un golpe? Comenta. Y suscríbete para conocer al resto.", "¿TE FIARÍAS?", sfx="Sting")],
    dict(texto=["¿QUIÉN ES", "RAUL?"], sub="GTA 6", estilo="lupa", concepto="Lupa."),
    "Raul Bautista, personaje de GTA 6, según su ficha oficial de Rockstar: un atracador de bancos veterano que siempre busca talento dispuesto a asumir los riesgos que traen las mayores recompensas.",
    ["Raul Bautista", "Raul GTA 6", "personajes GTA 6"], "📌 ¿Te fiarías de Raul? 👇",
    objetivo="Búsquedas de personajes con capturas oficiales."),
    "web oficial de Rockstar Games (ficha de Raul Bautista), Vandal, Gamereactor.")

V107 = oficial(mk("V107", "Brian_y_Cal", "PERSONAJES", "Brian y Cal, los socios de Jason",
    ["Brian y Cal: los socios de Jason en GTA 6", "¿Quiénes son Brian Heder y Cal Hampton?", "Los amigos de Jason en GTA 6", "GTA 6: así son Brian y Cal", "Brian Heder y Cal Hampton, explicados"],
    [F(P+"Brian Heder/Brian_Heder_01.jpg", "Estos son los socios de Jason en GTA 6. Primero, Brian Heder.", "BRIAN HEDER", 0.45, sfx="Golpe"),
     F(P+"Brian Heder/Brian_Heder_02.jpg", "Un traficante de la época dorada del contrabando en los Cayos. Aún mueve mercancía desde su astillero, con su tercera mujer, Lori.", "EL VETERANO", items=["Astillero en los Cayos", "Con su mujer, Lori"]),
     F(P+"Brian Heder/Brian_Heder_03.jpg", "Deja que Jason viva gratis en una de sus casas… a cambio de que le ayude con las extorsiones.", "ALQUILER GRATIS"),
     F(P+"Cal Hampton/Cal_Hampton_01.jpg", "Y este es Cal Hampton, amigo de Jason y socio de Brian.", "CAL HAMPTON", 0.85),
     F(P+"Cal Hampton/Cal_Hampton_02.jpg", "Prefiere quedarse en casa, escuchando las comunicaciones de la Guardia Costera e investigando cosas sospechosas en internet.", "EL DE CASA", items=["Radio de la Guardia Costera", "Investiga en internet"]),
     F(P+"Cal Hampton/Cal_Hampton_03.jpg", "¿Con cuál te quedas? Comenta. Y suscríbete para más personajes.", "¿BRIAN O CAL?", sfx="Sting")],
    dict(texto=["BRIAN", "Y CAL"], sub="GTA 6", estilo="lupa", concepto="Lupa."),
    "Brian Heder y Cal Hampton, según sus fichas oficiales de Rockstar: Brian es un traficante de la época dorada del contrabando en los Cayos que sigue moviendo mercancía desde su astillero con su tercera esposa, Lori, y deja a Jason vivir gratis en una de sus casas a cambio de ayuda con las extorsiones. Cal, amigo de Jason y socio de Brian, prefiere quedarse en casa escuchando las comunicaciones de la Guardia Costera e investigando actividades sospechosas en internet.",
    ["Brian Heder", "Cal Hampton", "personajes GTA 6"], "📌 ¿Brian o Cal? 👇",
    objetivo="Búsquedas de personajes con capturas oficiales."),
    "web oficial de Rockstar Games (fichas de Brian Heder y Cal Hampton), Vandal, Gamereactor.")

SHORTS = [V106, V107]
SCHED = []
