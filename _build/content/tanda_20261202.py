"""V111-V114 · Tanda del 02/12 (vuelta a 4 Shorts: la señal de frenazo no se repite; 29/11 mediana ≈ 574).
E1 (título): V111 B, V112 A, V113 B, V114 A.
V111 Segundo parche (30/11, 930.087.001 / 1.003.000): 117 arreglos según las notas de Rockstar, sin contenido nuevo;
  misiones que no dejaban avanzar; otro intento con el clima; en Xbox corrige la tasa de imágenes al reanudar, lo que según
  varios medios cierra el truco para pasar de 30 fps (TechPowerUp, PC Games, Sportskeeda, heise).
V112 ¿Expansión del mapa?: Stephen Donkin (vicepresidente de diseño de Rockstar) a Kotaku: el mapa se hizo pensando a largo
  plazo y hay zonas que podrían usarse si hay "una necesidad de jugabilidad o de historia"; nada confirmado
  (Kotaku vía Engadget, BGR).
V113 Armas a la vista: la gente reacciona si llevas un arma en público y la policía, con los rifles; Rob Nelson
  (Rockstar North) explica que lo de GTA 5 no encaja con el nivel de detalle de GTA 6 (GamesRadar, Dexerto, IBTimes).
V114 La rueda de armas: según Jason Schreier (Bloomberg), Rockstar pasó meses, si no años, probando alternativas a la rueda
  de armas para cargar menos armas, como en RDR2, y al final la mantuvo (TechRadar, Dexerto, Notebookcheck).
  Plano: menú de armas del Extended Look (958 s)."""
from content.common import S
from content.shorts3 import mk
from content.rk_pool import mezcla

PIE = "\n\nImágenes y vídeo: © Rockstar Games (material oficial de su web de descargas, incluido el Extended Look), con fines informativos. La voz está generada con IA. Mapa Abierto es un canal no oficial."


def M(clips, t, r, items=None, sfx=None):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), clips=clips)


def G(t, r, items=None, sfx=None, **kw):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), **kw)


def F(rel, t, r, fx=0.5, items=None, sfx=None):
    return dict(S("GRAFICO", t, rotulo=r, items=items or [], **({"sfx": sfx} if sfx else {})), foto=rel, fx=fx)


def oficial(v, fuentes):
    v["seo"]["descripcion"] = v["seo"]["descripcion"].split("\n\nVídeo realizado")[0] + "\n\nFuentes: " + fuentes + PIE
    v["oficial"] = True
    return v


V111 = oficial(mk("V111", "Segundo_parche", "NOTICIAS", "Segundo parche de GTA 6",
    ["GTA 6 recibe su segundo parche: 117 arreglos", "El segundo parche de GTA 6, explicado", "117 arreglos: el nuevo parche de GTA 6", "GTA 6 se actualiza otra vez", "Lo que cambia el segundo parche de GTA 6"],
    [M(mezcla("persecucion", "conducir", n=3), "GTA 6 ya tiene su segundo parche. Y es enorme.", "SEGUNDO PARCHE", sfx="Golpe"),
     G("Salió el 30 de noviembre para PS5 y Xbox Series. Según las notas de Rockstar, trae *117 arreglos*, sin contenido nuevo.", "117 ARREGLOS", items=["30 de noviembre", "Sin contenido nuevo"]),
     G("Corrige misiones que no te dejaban avanzar y otras que se quedaban atascadas.", "MISIONES ATASCADAS"),
     M(mezcla("atardecer", "agua", n=2), "Y vuelve a intentar arreglar el clima, que el primer parche no terminó de solucionar.", "OTRA VEZ, EL CLIMA"),
     G("En Xbox corrige la tasa de imágenes al volver al juego, lo que, según varios medios, cierra un truco para pasar de 30 fps.", "ADIÓS AL TRUCO", items=["Solo en Xbox"]),
     M(mezcla("noche", n=2), "¿Se te ha arreglado algo? Comenta, y suscríbete para el próximo parche.", "¿SE TE ARREGLÓ?", sfx="Sting")],
    dict(texto=["117", "ARREGLOS"], sub="GTA 6", estilo="stamp", concepto="Noticia."),
    "El segundo parche de GTA 6 llegó el 30/11/2026 a PS5 y Xbox Series X|S. Según las notas de Rockstar, trae 117 arreglos y ningún contenido nuevo: corrige misiones que impedían avanzar o se atascaban, vuelve a intentar arreglar el clima y, en Xbox, corrige la tasa de imágenes al reanudar el juego, lo que según varios medios cierra un truco para superar los 30 fps.",
    ["GTA 6 parche", "GTA 6 actualización", "GTA 6 update"], "📌 ¿Se te ha arreglado algo? 👇",
    objetivo="Noticia verificada (serie NOTICIAS). El primer parche hizo 943. E1-B."),
    "notas de Rockstar vía TechPowerUp, PC Games y Sportskeeda; heise.")

V112 = oficial(mk("V112", "Expansion_mapa", "NOTICIAS", "¿Habrá más mapa en GTA 6?",
    ["¿Crecerá el mapa de GTA 6? Esto dice Rockstar", "¿GTA 6 tendrá expansión del mapa?", "Rockstar habla del futuro del mapa de GTA 6", "¿Habrá más Leonida?", "El mapa de GTA 6 podría crecer"],
    [M(mezcla("aire", "atardecer", n=3), "¿Crecerá el mapa de GTA 6? Rockstar ha dejado una pista.", "¿MÁS MAPA?", sfx="Golpe"),
     G("Stephen Donkin, vicepresidente de diseño de Rockstar, contó a Kotaku que el mapa se hizo pensando a largo plazo.", "PENSADO A LARGO PLAZO", items=["Rockstar a Kotaku"]),
     G("Y que hay zonas que podrían usarse si hay una necesidad de jugabilidad o de historia.", "ZONAS EN RESERVA"),
     M(mezcla("agua", "aire", n=2), "Pero ojo: Rockstar no ha confirmado ninguna expansión. Es solo una puerta abierta.", "NADA CONFIRMADO"),
     M(mezcla("noche", n=2), "¿Qué zona te gustaría que añadieran? Comenta, y suscríbete para enterarte.", "¿QUÉ ZONA?", sfx="Sting")],
    dict(texto=["¿MÁS", "MAPA?"], sub="GTA 6", estilo="stamp", concepto="Pregunta."),
    "Stephen Donkin, vicepresidente de diseño de Rockstar, contó a Kotaku que el mapa de GTA 6 se construyó pensando a largo plazo y que hay zonas que podrían usarse si hay una necesidad de jugabilidad o de historia. Rockstar no ha confirmado ninguna expansión del mapa.",
    ["GTA 6 mapa", "GTA 6 expansión", "GTA 6 DLC"], "📌 ¿Qué zona añadirías? 👇",
    objetivo="'mapa gta 6' (43.881) con ángulo nuevo. E1-A."),
    "Rockstar a Kotaku, vía Engadget y BGR.")

V113 = oficial(mk("V113", "Armas_a_la_vista", "PREGUNTA RÁPIDA", "Armas a la vista en GTA 6",
    ["En GTA 6 la gente reacciona si llevas un arma", "GTA 6 ya no te deja pasear con un rifle", "Ojo con sacar el arma en GTA 6", "Las armas en GTA 6 cambian así", "Por qué en GTA 6 no puedes ir armado sin más"],
    [M(mezcla("persecucion", n=3), "En GTA 6 ya no puedes pasear con un rifle como si nada.", "ARMAS A LA VISTA", sfx="Golpe"),
     M(mezcla("gente", n=2), "Si llevas un arma a la vista, la gente reacciona y se aparta.", "LA GENTE REACCIONA"),
     M(mezcla("persecucion", "noche", n=2), "Y si es un rifle, la policía también puede reaccionar.", "LA POLICÍA, TAMBIÉN"),
     G("Rob Nelson, de Rockstar North, explicó que lo de GTA 5, sacar una escopeta de la nada, no encaja con el nivel de detalle de GTA 6.", "ADIÓS A LO DE GTA 5", items=["Más realismo"]),
     M(mezcla("atardecer", n=2), "¿Te gusta el cambio o prefieres lo de antes? Comenta.", "¿TE GUSTA?", sfx="Sting")],
    dict(texto=["ARMAS", "A LA VISTA"], sub="GTA 6", estilo="stamp", concepto="Cambio."),
    "En GTA 6 la gente reacciona si llevas un arma a la vista y la policía puede reaccionar ante un rifle. Rob Nelson, de Rockstar North, explicó que el sistema de GTA 5, en el que podías sacar una escopeta de la nada, no encaja con el nivel de detalle de GTA 6.",
    ["GTA 6 armas", "GTA 6 cambios", "GTA 6 realismo"], "📌 ¿Te gusta el cambio? 👇",
    objetivo="Curiosidad de mecánica (rinden: estrellas 949, policía 1.418). E1-B."),
    "GamesRadar, Dexerto, IBTimes (declaraciones de Rob Nelson, Rockstar North).")

V114 = oficial(mk("V114", "Rueda_armas", "PREGUNTA RÁPIDA", "La rueda de armas de GTA 6",
    ["¿Por qué GTA 6 tiene rueda de armas?", "Rockstar intentó quitar la rueda de armas de GTA 6", "La historia de la rueda de armas de GTA 6", "¿Rueda de armas en GTA 6? Casi no la hay", "Lo que Rockstar probó para la rueda de armas"],
    [F("x_EL_stills/menu_armas.jpg", "¿Sabías que GTA 6 casi se queda sin rueda de armas?", "¿RUEDA DE ARMAS?", sfx="Golpe"),
     G("Según el periodista Jason Schreier, de Bloomberg, Rockstar pasó meses, si no años, probando alternativas.", "MESES PROBANDO", items=["Según Bloomberg"]),
     G("La idea: llevar menos armas encima, al estilo de Red Dead Redemption 2.", "MENOS ARMAS ENCIMA"),
     F("x_EL_stills/menu_armas.jpg", "Pero al final se quedaron con la rueda. Esta es la que se ve en el juego.", "AL FINAL, LA RUEDA"),
     M(mezcla("atardecer", n=2), "¿Rueda o algo más realista? Comenta, y suscríbete para más curiosidades.", "¿Y TÚ?", sfx="Sting")],
    dict(texto=["¿RUEDA", "DE ARMAS?"], sub="GTA 6", estilo="lupa", concepto="Lupa."),
    "Según Jason Schreier (Bloomberg), Rockstar pasó meses, si no años, probando alternativas a la rueda de armas en GTA 6 para llevar menos armas encima, al estilo de Red Dead Redemption 2, y al final mantuvo la rueda.",
    ["GTA 6 armas", "GTA 6 rueda de armas", "GTA 6 curiosidades"], "📌 ¿Rueda o algo más realista? 👇",
    objetivo="'gta 6 curiosidades' (48.896) y menú de armas (idea 16). E1-A."),
    "Bloomberg (Jason Schreier) vía TechRadar, Dexerto y Notebookcheck.")

SHORTS = [V111, V112, V113, V114]
SCHED = []
