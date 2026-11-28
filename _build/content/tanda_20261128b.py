"""V99-V103 · Sustitución de Shorts antiguos por preguntas y noticias (aprobado por el propietario el 28/11).
V99 ¿Cuánto dura GTA 6?: Rob Nelson (Rockstar North) tardó unas 80 h en la historia con algo de contenido opcional
  (The New York Times vía TechRadar y Dexerto); las guías calculan 50–70 h solo historia y unas 90 misiones
  (Dexerto, Screen Rant, Game8). Rockstar no ha dado cifra oficial.
V100 ¿Qué nota tiene GTA 6?: Metascore 99 en PS5 con ~150 críticas, empatado con Ocarina of Time; OpenCritic 99; nota de
  usuarios en Metacritic mucho más baja, en torno a 5,6 (Dot Esports, GTABase, Shattered). Cifras que cambian: 'a 25/11'.
V101 ¿Cómo ganar dinero en GTA 6?: guías coinciden en asaltar operaciones ilegales y vender la mercancía, vender coches a
  Moses y las inmersiones de Kenton; lo grande llega más tarde con los golpes (Vice, KeenGamer, G2A).
V102 GTA 6 vs GTA 5: 2 protagonistas frente a 3; 6 estrellas de búsqueda frente a 5; Leonida (Florida) frente a Los Santos
  (California); solo PS5 y Xbox Series; 30 fps en consola (Rockstar; datos de GTA V de Rockstar/Guinness).
V103 NOTICIAS de la semana (30/11): primer parche (23/11), cierre de ports no oficiales a PC, récord de ventas de Take-Two
  y banda sonora de Justice (11/12). Todo ya verificado en V92, V94, V97 y V98."""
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


V99 = oficial(mk("V99", "Cuanto_dura", "PREGUNTA RÁPIDA", "¿Cuánto dura GTA 6?",
    ["¿Cuánto dura GTA 6? Las horas reales", "¿Cuántas horas dura la historia de GTA 6?", "GTA 6: cuánto se tarda en pasarlo", "¿GTA 6 es largo? Esto dura", "Lo que dura GTA 6, según Rockstar"],
    [M(mezcla("conducir", "aire", n=3), "¿Cuánto dura GTA 6? Prepárate, porque va para largo.", "¿CUÁNTO DURA?", sfx="Golpe"),
     G("Rob Nelson, de Rockstar North, contó que a él le llevó unas *80 horas* la historia con algo de contenido opcional.", "UNAS 80 HORAS", items=["Dato de Rockstar North", "Historia + algo de extra"]),
     G("Si vas solo a la historia, las guías calculan entre 50 y 70 horas, con unas 90 misiones.", "SOLO HISTORIA", items=["50–70 horas", "Unas 90 misiones"]),
     M(mezcla("agua", "atardecer", n=2), "Y si quieres hacerlo todo, mucho más. Rockstar no ha dado una cifra oficial.", "Y SI LO HACES TODO…"),
     M(mezcla("noche", n=2), "¿Cuántas horas llevas tú? Te leo.", "¿CUÁNTAS LLEVAS?", sfx="Sting")],
    dict(texto=["¿CUÁNTO", "DURA?"], sub="GTA 6", estilo="stamp", concepto="Pregunta."),
    "Rob Nelson, de Rockstar North, contó a The New York Times que la historia de GTA 6 con algo de contenido opcional le llevó unas 80 horas. Las guías calculan entre 50 y 70 horas solo para la historia, con unas 90 misiones. Rockstar no ha dado una cifra oficial.",
    ["cuánto dura GTA 6", "GTA 6 duración", "GTA 6 horas"], "📌 ¿Cuántas horas llevas? 👇",
    objetivo="Búsqueda 'cuánto dura gta 6' (pregunta frecuente tras el lanzamiento)."),
    "The New York Times vía TechRadar y Dexerto; Screen Rant, Game8.")

V100 = oficial(mk("V100", "Nota_GTA6", "PREGUNTA RÁPIDA", "¿Qué nota tiene GTA 6?",
    ["¿Qué nota tiene GTA 6? Críticos vs jugadores", "GTA 6 tiene un 99… y un 5,6", "La nota de GTA 6 en Metacritic, explicada", "GTA 6: el juego mejor valorado de la historia", "¿Es GTA 6 el mejor juego de la historia?"],
    [M(mezcla("persecucion", "noche", n=3), "¿Qué nota tiene GTA 6? Depende de a quién preguntes.", "¿QUÉ NOTA TIENE?", sfx="Golpe"),
     G("La prensa le da un *99* en Metacritic, con unas 150 críticas. Es la nota más alta de la web, empatado con Zelda: Ocarina of Time.", "PRENSA: 99", items=["~150 críticas", "Empate con Ocarina of Time"]),
     G("En OpenCritic, otra web que reúne críticas, también tiene un 99.", "OPENCRITIC: 99"),
     M(mezcla("gente", "club", n=2), "Pero la nota de los usuarios en Metacritic es mucho más baja: ronda el 5,6 sobre 10.", "USUARIOS: ~5,6", items=["Cifra que va cambiando"]),
     M(mezcla("atardecer", n=2), "¿Y tú qué nota le pones? Te leo.", "¿TU NOTA?", sfx="Sting")],
    dict(texto=["99", "VS 5,6"], sub="GTA 6", estilo="stamp", concepto="Cifras."),
    "A 25/11/2026, GTA 6 tiene un 99 de la prensa en Metacritic (versión de PS5, unas 150 críticas), la nota más alta de la web empatada con The Legend of Zelda: Ocarina of Time, y un 99 en OpenCritic. La nota de usuarios en Metacritic es mucho más baja, en torno a 5,6 sobre 10, y va cambiando.",
    ["GTA 6 nota", "GTA 6 Metacritic", "GTA 6 análisis"], "📌 ¿Qué nota le pones tú? 👇",
    objetivo="Búsquedas 'gta 6 review' (26.002) y 'gta 6 analisis' (22.428)."),
    "Dot Esports, GTABase, Shattered (datos de Metacritic y OpenCritic).")

V101 = oficial(mk("V101", "Ganar_dinero", "PREGUNTA RÁPIDA", "¿Cómo ganar dinero en GTA 6?",
    ["Cómo ganar dinero rápido en GTA 6 (al principio)", "3 formas de ganar dinero al empezar GTA 6", "¿Cómo conseguir dinero en GTA 6?", "El dinero en GTA 6: por dónde empezar", "Ganar dinero en GTA 6 sin complicarte"],
    [M(mezcla("persecucion", "conducir", n=3), "¿Cómo se gana dinero al empezar GTA 6? Esto es lo que recomiendan las guías.", "¿CÓMO GANAR DINERO?", sfx="Golpe"),
     G("Uno: asaltar las operaciones ilegales que salen en el mapa y vender lo que consigues.", "1. OPERACIONES ILEGALES"),
     G("Dos: robar coches y vendérselos a Moses, un comprador del juego.", "2. COCHES PARA MOSES"),
     M(mezcla("agua", n=2), "Tres: las inmersiones en busca de tesoros con Kenton, sin tiroteos.", "3. INMERSIONES"),
     G("Los golpes grandes, los que de verdad dan dinero, llegan más adelante en la historia.", "LO GORDO, DESPUÉS"),
     M(mezcla("atardecer", n=2), "¿Cuál es tu forma favorita de ganar dinero? Te leo.", "¿Y LA TUYA?", sfx="Sting")],
    dict(texto=["DINERO", "RÁPIDO"], sub="GTA 6", estilo="stamp", concepto="Guía."),
    "Según varias guías, las formas más útiles de ganar dinero al empezar GTA 6 son asaltar las operaciones ilegales del mapa y vender lo conseguido, vender coches a Moses y hacer las inmersiones en busca de tesoros con Kenton. Los golpes grandes llegan más adelante en la historia.",
    ["GTA 6 dinero", "cómo ganar dinero GTA 6", "GTA 6 dinero rápido"], "📌 ¿Cuál es tu forma favorita? 👇",
    objetivo="Búsqueda 'como ganar dinero con gta 6' (55.819 global)."),
    "Vice, KeenGamer, G2A News.")

V102 = oficial(mk("V102", "GTA6_vs_GTA5", "PREGUNTA RÁPIDA", "GTA 6 vs GTA 5",
    ["GTA 6 vs GTA 5: 4 diferencias que se ven", "GTA 6 contra GTA 5: lo que cambia", "¿En qué se diferencia GTA 6 de GTA 5?", "De GTA 5 a GTA 6: así ha cambiado", "GTA 6 vs GTA 5, cara a cara"],
    [M(mezcla("conducir", "persecucion", n=3), "GTA 6 contra GTA 5. Cuatro diferencias que se notan desde el primer minuto.", "GTA 6 VS GTA 5", sfx="Golpe"),
     G("Uno: protagonistas. GTA 5 tenía tres. GTA 6 tiene dos, Jason y Lucia.", "1. PROTAGONISTAS", items=["GTA 5 · 3", "GTA 6 · 2"]),
     M(mezcla("persecucion", n=2), "Dos: la policía. En GTA 5 el máximo eran cinco estrellas. En GTA 6 vuelven las seis.", "2. ESTRELLAS", items=["GTA 5 · 5", "GTA 6 · 6"]),
     G("Tres: el lugar. GTA 5 era Los Santos, inspirado en California. GTA 6 es Leonida, inspirado en Florida.", "3. EL MAPA", items=["GTA 5 · Los Santos", "GTA 6 · Leonida"]),
     G("Cuatro: las consolas. GTA 6 solo está en PS5 y Xbox Series, sin PC por ahora.", "4. CONSOLAS", items=["Solo PS5 y Xbox Series", "Sin PC por ahora"]),
     M(mezcla("atardecer", n=2), "¿Cuál te gusta más? Comenta.", "¿CUÁL PREFIERES?", sfx="Sting")],
    dict(texto=["GTA 6", "VS GTA 5"], sub="CARA A CARA", estilo="stamp", concepto="Comparación."),
    "Cuatro diferencias entre GTA 6 y GTA 5: dos protagonistas (Jason y Lucia) frente a tres; seis estrellas de búsqueda frente a cinco; Leonida, inspirado en Florida, frente a Los Santos, inspirado en California; y GTA 6 solo está en PS5 y Xbox Series X|S, sin versión de PC anunciada.",
    ["GTA 6 vs GTA 5", "GTA 5 vs GTA 6", "diferencias GTA 6 GTA 5"], "📌 ¿Cuál prefieres? 👇",
    objetivo="Búsquedas 'gta 6 vs gta 5' (27.132) y 'gta 5 vs gta 6' (12.974)."),
    "Rockstar Games (webs oficiales de GTA V y GTA VI), Take-Two, IGN.")

V103 = oficial(mk("V103", "Noticias_semana_1", "NOTICIAS", "Noticias de GTA 6 de la semana",
    ["Noticias de GTA 6: lo que ha pasado esta semana", "GTA 6 esta semana: 4 noticias", "Todo lo que ha pasado con GTA 6 esta semana", "GTA 6: las noticias de la semana en 30 segundos", "Resumen semanal de GTA 6"],
    [M(mezcla("persecucion", "noche", n=3), "Las cuatro noticias de GTA 6 de esta semana, en treinta segundos.", "NOTICIAS DE LA SEMANA", sfx="Golpe"),
     G("Uno: el primer parche, que arregla cierres, el autoguardado y el nivel de búsqueda.", "1. PRIMER PARCHE"),
     G("Dos: se han cerrado varios proyectos para pasar GTA 6 a PC sin permiso. Versión oficial de PC, todavía ninguna.", "2. SIN PC OFICIAL"),
     G("Tres: según Take-Two, 3.790 millones de dólares en el primer día. Récord del entretenimiento.", "3. RÉCORD DE VENTAS", items=["3.790 M$ el primer día"]),
     M(mezcla("club", "atardecer", n=2), "Y cuatro: la banda sonora de Justice sale el 11 de diciembre.", "4. BANDA SONORA"),
     M(mezcla("conducir", n=2), "¿Qué noticia te ha sorprendido más? Te leo.", "¿CUÁL TE QUEDAS?", sfx="Sting")],
    dict(texto=["NOTICIAS", "DE LA SEMANA"], sub="GTA 6", estilo="stamp", concepto="Resumen."),
    "Las noticias de GTA 6 de la semana: el primer parche (23/11) arregla cierres, el autoguardado y un fallo del nivel de búsqueda; se han cerrado varios proyectos no oficiales para pasar el juego a PC, que sigue sin versión oficial; Take-Two anunció 3.790 millones de dólares en ventas el primer día; y la banda sonora original de Justice sale el 11 de diciembre.",
    ["noticias GTA 6", "GTA 6 novedades", "GTA 6 noticias"], "📌 ¿Qué noticia te ha sorprendido más? 👇",
    objetivo="Serie semanal NOTICIAS: 'noticias gta 6' (26.498), 'gta 6 novedades' (20.319)."),
    "Rockstar (notas del parche y web de música), Take-Two, Push Square, Kotaku, Decrypt, GamingBolt.")

SHORTS = [V99, V100, V101, V102, V103]
SCHED = []
