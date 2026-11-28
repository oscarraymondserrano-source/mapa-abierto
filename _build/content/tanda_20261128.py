"""V97-V98 · NOTICIAS verificadas (28/11).
V97 Récord de ventas: Take-Two (nota del 20/11/2026, también en su 8-K ante la SEC): 3.790 millones de dólares en ventas
  minoristas del primer día, récord de entretenimiento en cualquier medio; 32,5 millones de unidades vendidas antes del
  lanzamiento (Take-Two vía Fox Business). Referencia: GTA V, 815,7 M$ en 24 h (Guinness World Records).
  Cifra de la compañía: se dice así ("según Take-Two").
V98 Banda sonora original de Justice: sale el 11/12/2026 en streaming, CD y vinilo, 30 temas más extras digitales; ya está
  el adelanto 'Pusher' con Gesaffelstein (web de Rockstar, GamingBolt, Inven Global, Worthplaying). Sin audio de Justice."""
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


V97 = oficial(mk("V97", "Record_ventas", "NOTICIAS", "GTA 6 rompe el récord de ventas",
    ["GTA 6 ingresó 3.790 millones en su primer día", "El récord de GTA 6 que nadie había conseguido", "GTA 6 vende más que cualquier película o juego", "3.790 millones: el primer día de GTA 6", "GTA 6 pulveriza el récord de GTA 5"],
    [M(mezcla("persecucion", "noche", n=3), "GTA 6 acaba de batir el récord de ventas de todo el entretenimiento. Y no por poco.", "RÉCORD DE VENTAS", sfx="Golpe"),
     G("Según Take-Two, la dueña de Rockstar, vendió *3.790 millones de dólares* en su primer día.", "3.790 MILLONES", items=["Ventas del primer día", "Dato de Take-Two"]),
     G("La compañía dice que es el mayor estreno de la historia del entretenimiento, en cualquier medio: juegos, películas o música.", "RÉCORD ABSOLUTO"),
     M(mezcla("gente", "club", n=2), "Y antes de salir ya llevaba *32,5 millones* de copias vendidas.", "32,5 M ANTES DE SALIR"),
     G("Para comparar: GTA 5 hizo unos 815 millones en sus primeras 24 horas, el récord hasta ahora según Guinness.", "GTA 5: 815 M", items=["GTA 5 · 815,7 M$ (24 h)", "GTA 6 · 3.790 M$ (día 1)"]),
     M(mezcla("atardecer", n=2), "¿Tú lo compraste el primer día? Te leo.", "¿EL PRIMER DÍA?", sfx="Sting")],
    dict(texto=["3.790", "MILLONES"], sub="GTA 6", estilo="stamp", concepto="Cifra."),
    "Según Take-Two, la dueña de Rockstar, GTA 6 generó 3.790 millones de dólares en ventas minoristas el primer día, récord del entretenimiento en cualquier medio, y había vendido 32,5 millones de unidades antes del lanzamiento. Como referencia, GTA V hizo 815,7 millones en sus primeras 24 horas, el récord según Guinness World Records.",
    ["GTA 6 ventas", "GTA 6 récord", "GTA 6 millones"], "📌 ¿Lo compraste el primer día? 👇",
    objetivo="Noticia oficial de la semana (serie NOTICIAS)."),
    "nota de prensa de Take-Two (20/11/2026), Fox Business, Guinness World Records.")

V98 = oficial(mk("V98", "Banda_sonora_Justice", "NOTICIAS", "La banda sonora de GTA 6 ya tiene fecha",
    ["La banda sonora de GTA 6 sale el 11 de diciembre", "Justice y la música de GTA 6: fecha y detalles", "GTA 6 tendrá disco: la banda sonora de Justice", "La música original de GTA 6, en vinilo", "Ya hay fecha para la banda sonora de GTA 6"],
    [M(mezcla("noche", "club", n=3), "La música original de GTA 6 sale en disco. Y ya tiene fecha.", "BANDA SONORA", sfx="Golpe"),
     G("La compone Justice, el dúo francés de música electrónica. Sale el 11 de diciembre.", "11 DE DICIEMBRE", items=["Dúo francés Justice", "Música original del juego"]),
     G("Tendrá 30 temas, más extras digitales, en plataformas de música, en CD y en vinilo.", "30 TEMAS", items=["Streaming", "CD y vinilo"]),
     M(mezcla("conducir", "aire", n=2), "Y ya hay un adelanto: Pusher, con el productor Gesaffelstein.", "YA HAY ADELANTO"),
     M(mezcla("atardecer", n=2), "¿Qué te parece la música de GTA 6? Comenta.", "¿TE GUSTA?", sfx="Sting")],
    dict(texto=["BANDA", "SONORA"], sub="GTA 6", estilo="stamp", concepto="Noticia."),
    "La banda sonora original de GTA 6, compuesta por el dúo francés Justice, sale el 11 de diciembre de 2026 en plataformas de streaming, CD y vinilo, con 30 temas y extras digitales. Ya está disponible el adelanto 'Pusher', con Gesaffelstein.",
    ["GTA 6 banda sonora", "GTA 6 música", "Justice GTA 6"], "📌 ¿Qué te parece la música de GTA 6? 👇",
    objetivo="Noticia oficial (serie NOTICIAS)."),
    "web oficial de Rockstar (música de GTA VI), GamingBolt, Inven Global.")

SHORTS = [V97, V98]
SCHED = []
