"""V104-V105 · Tanda del 29/11. Ambas cierran con llamada a suscribirse (acción de la revisión semanal: suscriptores por
1.000 visualizaciones ~0,4, por debajo del umbral de 0,5).
V104 LA COMUNIDAD · récord de streaming: ~420 M de horas vistas la primera semana (casi el triple del récord anterior,
  la beta cerrada de Valorant de 2020); pico de 7,9 M de espectadores a la vez sumando plataformas; Twitch ~45 % de las
  horas; 1.056 canales batieron su récord personal; el más visto, TheBurntPeanut, 11,43 M de horas
  (Streams Charts, Dexerto, IBTimes). Sin imágenes de streamers.
V105 La historia de GTA 6 sin spoilers: textos oficiales de Rockstar (web de GTA VI: fichas de Jason y Lucia y
  presentación), recogidos también en su Newswire."""
from content.common import S
from content.shorts3 import mk
from content.rk_pool import mezcla

PIE = "\n\nImágenes y vídeo: © Rockstar Games (material oficial de su web de descargas, incluido el Extended Look), con fines informativos. La voz está generada con IA. Mapa Abierto es un canal no oficial."


def M(clips, t, r, items=None, sfx=None):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), clips=clips)


def G(t, r, items=None, sfx=None, **kw):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), **kw)


def oficial(v, fuentes):
    v["seo"]["descripcion"] = v["seo"]["descripcion"].split("\n\nVídeo realizado")[0] + "\n\nFuentes: " + fuentes + PIE
    v["oficial"] = True
    return v


V104 = oficial(mk("V104", "Record_streaming", "LA COMUNIDAD", "GTA 6, el mayor estreno en directos",
    ["GTA 6 rompe el récord de directos: 420 millones de horas", "Nadie había visto tanto un juego en directo", "El récord de streaming de GTA 6, explicado", "420 millones de horas viendo GTA 6", "GTA 6 arrasa en Twitch, YouTube y Kick"],
    [M(mezcla("persecucion", "noche", n=3), "GTA 6 ha hecho historia también en los directos. Y por mucho.", "RÉCORD EN DIRECTO", sfx="Golpe"),
     G("En su primera semana se vieron unos *420 millones de horas* de directos de GTA 6, según Streams Charts.", "420 M DE HORAS", items=["Primera semana", "Según Streams Charts"]),
     G("Casi el triple del récord anterior, que tenía la beta de Valorant desde 2020.", "CASI EL TRIPLE"),
     M(mezcla("gente", "club", n=2), "El día del estreno llegó a casi *ocho millones* de personas viéndolo a la vez, sumando Twitch, YouTube y Kick.", "7,9 M A LA VEZ", items=["Twitch · ~45 % de las horas"]),
     G("Y más de mil canales batieron su propio récord de espectadores con el juego.", "+1.000 RÉCORDS"),
     M(mezcla("atardecer", n=2), "¿Lo viste en directo o jugando? Y si te gustan estos datos, suscríbete.", "¿Y TÚ?", sfx="Sting")],
    dict(texto=["420 M", "DE HORAS"], sub="GTA 6", estilo="stamp", concepto="Cifra."),
    "Según Streams Charts, GTA 6 sumó unos 420 millones de horas vistas en directos durante su primera semana, casi el triple del récord anterior (la beta cerrada de Valorant, 2020). El día del estreno alcanzó un pico de 7,9 millones de espectadores simultáneos sumando plataformas, con Twitch en torno al 45 % de las horas, y 1.056 canales batieron su récord personal de espectadores.",
    ["GTA 6 Twitch", "GTA 6 récord directos", "GTA 6 streams"], "📌 ¿Lo viste en directo? 👇",
    objetivo="Serie LA COMUNIDAD (la del vídeo de Rubius, 1.064 visualizaciones)."),
    "Streams Charts, Dexerto, IBTimes.")

V105 = oficial(mk("V105", "Historia_sin_spoilers", "PREGUNTA RÁPIDA", "La historia de GTA 6 sin spoilers",
    ["La historia de GTA 6 sin spoilers", "¿De qué va GTA 6? Sin spoilers", "GTA 6: la historia en 30 segundos", "Jason y Lucia: de qué va GTA 6", "La trama de GTA 6, sin destripar nada"],
    [M(mezcla("conducir", "atardecer", n=3), "¿De qué va GTA 6? Te lo cuento sin un solo spoiler.", "SIN SPOILERS", sfx="Golpe"),
     G("Jason y Lucia saben que lo tienen todo en contra. Un golpe fácil sale mal y acaban en el lado más oscuro de Leonida.", "UN GOLPE QUE SALE MAL"),
     G("Jason se crio entre estafadores, pasó por el ejército y ahora trabaja para traficantes en los Cayos.", "JASON"),
     G("Lucia acaba de salir de la cárcel y quiere la buena vida que su madre soñaba desde Liberty City.", "LUCIA"),
     M(mezcla("noche", n=2), "Y conocerse puede ser lo mejor… o lo peor que les ha pasado. Es lo que cuenta Rockstar.", "¿LO MEJOR O LO PEOR?"),
     M(mezcla("aire", n=2), "¿Con quién te quedas, Jason o Lucia? Y suscríbete si quieres más GTA 6.", "¿JASON O LUCIA?", sfx="Sting")],
    dict(texto=["SIN", "SPOILERS"], sub="LA HISTORIA", estilo="stamp", concepto="Sinopsis."),
    "La historia de GTA 6 según los textos oficiales de Rockstar: Jason y Lucia saben que lo tienen todo en contra, y cuando un golpe fácil sale mal acaban en el lado más oscuro de Leonida. Jason se crio entre estafadores, pasó por el ejército y trabaja para traficantes en los Cayos; Lucia acaba de salir de la cárcel y quiere la buena vida que su madre soñaba desde Liberty City. Conocerse puede ser lo mejor o lo peor que les ha pasado.",
    ["GTA 6 historia", "de qué va GTA 6", "GTA 6 sin spoilers"], "📌 ¿Jason o Lucia? 👇",
    objetivo="Búsqueda 'gta 6 historia' (11.595/mes en ES)."),
    "web oficial de Rockstar Games (fichas de Jason y Lucia y presentación de GTA VI), Rockstar Newswire.")

SHORTS = [V104, V105]
SCHED = []
