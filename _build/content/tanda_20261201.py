"""V108-V110 · Tanda del 01/12 (3 Shorts el 03/12 por la señal de frenazo del 28/11).
Experimento E1 (título): V108 = B (afirmación); V109 y V110 = A (pregunta).
V108 GTA 6 en PC, el informe: GamesBeat, con cuatro fuentes anónimas del sector, dice que Rockstar apunta al primer
  trimestre de 2027 para PC; Rockstar no lo ha confirmado ni ha comentado (GamesBeat, Vice, Wccftech). Sin fecha oficial.
V109 ¿Leonida es Florida?: Leonida es la versión de Florida de Rockstar; Vice City (Miami), los Cayos de Leonida
  (Cayos de Florida) y Grassrivers (Everglades). Ya verificado en V8x de zonas (web oficial de Rockstar, IGN, GamesRadar).
V110 LA COMUNIDAD · el streamer más visto: TheBurntPeanut, 11,43 M de horas vistas la primera semana, sobre todo en
  YouTube (Streams Charts, Dexerto). Sin imágenes del streamer."""
from content.common import S
from content.shorts3 import mk
from content.rk_pool import mezcla

PIE = "\n\nImágenes y vídeo: © Rockstar Games (material oficial de su web de descargas, incluido el Extended Look), con fines informativos. La voz está generada con IA. Mapa Abierto es un canal no oficial."
PL = "x_GTAVI_Screenshots/Places/"


def M(clips, t, r, items=None, sfx=None):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), clips=clips)


def G(t, r, items=None, sfx=None, **kw):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), **kw)


def F(rel, t, r, fx=0.5, items=None, sfx=None):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), foto=PL + rel, fx=fx)


def oficial(v, fuentes):
    v["seo"]["descripcion"] = v["seo"]["descripcion"].split("\n\nVídeo realizado")[0] + "\n\nFuentes: " + fuentes + PIE
    v["oficial"] = True
    return v


V108 = oficial(mk("V108", "PC_informe_2027", "NOTICIAS", "GTA 6 en PC: el último informe",
    ["GTA 6 en PC: lo que dice el último informe", "GTA 6 en PC en 2027, según un informe", "GTA 6 llegaría a PC a principios de 2027", "El informe sobre GTA 6 en PC, explicado", "GTA 6 en PC: lo que se sabe y lo que no"],
    [M(mezcla("persecucion", "conducir", n=3), "GTA 6 en PC a principios de 2027. Eso dice un informe. Pero ojo con el matiz.", "GTA 6 EN PC", sfx="Golpe"),
     G("El medio GamesBeat asegura, con cuatro fuentes del sector, que Rockstar apunta al primer trimestre de 2027.", "PRIMER TRIMESTRE 2027", items=["Según GamesBeat", "4 fuentes anónimas"]),
     G("Pero Rockstar no lo ha confirmado. Ni fecha, ni tienda, ni anuncio de versión para PC.", "SIN CONFIRMAR", items=["Rockstar no comenta", "Sin fecha oficial"]),
     M(mezcla("noche", n=2), "Hoy, GTA 6 sigue siendo solo de PS5 y Xbox Series.", "SOLO CONSOLAS"),
     M(mezcla("atardecer", n=2), "¿Esperarás al PC? Comenta, y suscríbete para enterarte cuando sea oficial.", "¿ESPERAS?", sfx="Sting")],
    dict(texto=["PC", "EN 2027?"], sub="GTA 6", estilo="stamp", concepto="Noticia."),
    "Según GamesBeat, que cita a cuatro fuentes anónimas del sector, Rockstar apunta al primer trimestre de 2027 para lanzar GTA 6 en PC. Rockstar no lo ha confirmado ni ha anunciado versión, fecha o tienda para PC; hoy el juego solo está en PS5 y Xbox Series X|S.",
    ["GTA 6 PC", "GTA 6 PC 2027", "GTA 6 PC fecha"], "📌 ¿Esperarás a la versión de PC? 👇",
    objetivo="'gta 6 pc' (44.740) — el Short de PC del 28/11 hizo 918. E1 variante B (afirmación)."),
    "GamesBeat, Vice, Wccftech.")

V109 = oficial(mk("V109", "Leonida_Florida", "PREGUNTA RÁPIDA", "¿Leonida es Florida?",
    ["¿Leonida es Florida? Así se parecen", "¿GTA 6 pasa en Florida?", "Leonida y Florida: los parecidos", "¿Dónde transcurre GTA 6 en realidad?", "Leonida es Florida (más o menos)"],
    [M(mezcla("aire", "atardecer", n=3), "¿GTA 6 pasa en Florida? Casi.", "¿ES FLORIDA?", sfx="Golpe"),
     G("Leonida es la versión de Florida que ha creado Rockstar. Y cada zona tiene su parecido.", "LEONIDA = FLORIDA"),
     M(mezcla("aire", "club", n=2), "Vice City es su Miami.", "VICE CITY = MIAMI"),
     F("Leonida Keys/Leonida_Keys_01.jpg", "Los Cayos de Leonida son los Cayos de Florida, con islas unidas por puentes sobre el mar.", "LOS CAYOS"),
     F("Grassrivers/Grassrivers_01.jpg", "Y Grassrivers son los Everglades: pantanos, hidrodeslizadores y caimanes.", "GRASSRIVERS = EVERGLADES"),
     M(mezcla("atardecer", n=2), "¿Has estado en Florida? Comenta. Y suscríbete para más.", "¿HAS ESTADO?", sfx="Sting")],
    dict(texto=["¿ES", "FLORIDA?"], sub="LEONIDA", estilo="stamp", concepto="Pregunta."),
    "Leonida, el estado de GTA 6, es la versión de Florida de Rockstar: Vice City se basa en Miami, los Cayos de Leonida en los Cayos de Florida y Grassrivers en los Everglades.",
    ["GTA 6 Florida", "Leonida GTA 6", "GTA 6 Leonida"], "📌 ¿Has estado en Florida? 👇",
    objetivo="'gta 6 leonida' (8.785). E1 variante A (pregunta)."),
    "web oficial de Rockstar Games (Leonida), IGN, GamesRadar.")

V110 = oficial(mk("V110", "Streamer_mas_visto", "LA COMUNIDAD", "El streamer más visto de GTA 6",
    ["¿Quién fue el streamer más visto de GTA 6?", "El streamer que más gente juntó con GTA 6", "No es Rubius: el más visto de GTA 6", "¿Quién arrasó en directo con GTA 6?", "El rey de los directos de GTA 6"],
    [M(mezcla("persecucion", "noche", n=3), "¿Quién fue el streamer más visto de GTA 6 en su primera semana? Probablemente no es quien piensas.", "¿QUIÉN FUE?", sfx="Golpe"),
     G("Según Streams Charts, fue TheBurntPeanut.", "EL MÁS VISTO", items=["TheBurntPeanut", "Según Streams Charts"]),
     G("Sus directos sumaron *11,43 millones de horas* vistas en esa semana.", "11,43 M DE HORAS"),
     M(mezcla("conducir", n=2), "Y lo hizo sobre todo en YouTube, no en Twitch.", "SOBRE TODO EN YOUTUBE"),
     M(mezcla("atardecer", n=2), "¿A quién viste tú jugar? Comenta. Y suscríbete para más datos de la comunidad.", "¿A QUIÉN VISTE?", sfx="Sting")],
    dict(texto=["¿EL MÁS", "VISTO?"], sub="GTA 6", estilo="quiz", concepto="Pregunta."),
    "Según Streams Charts, el streamer más visto de GTA 6 en su primera semana fue TheBurntPeanut, con 11,43 millones de horas vistas, sobre todo en YouTube.",
    ["GTA 6 streamer", "GTA 6 directos", "TheBurntPeanut GTA 6"], "📌 ¿A quién viste jugar? 👇",
    objetivo="Serie LA COMUNIDAD. E1 variante A (pregunta)."),
    "Streams Charts, Dexerto.")

SHORTS = [V108, V109, V110]
SCHED = []
