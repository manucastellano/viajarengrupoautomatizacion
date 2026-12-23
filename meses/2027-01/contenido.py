"""Contenido de enero 2027, estilo "revista" (inspirado en el análisis de @sivola.es del 22/12/2026).

Cada pieza es un dict con los datos de `Pieza` y la lista de láminas a renderizar. Las fotos se nombran por clave
(ver `fotos.json`: archivo, autor, licencia). Datos verificados el 22/12/2026:
- Concha del Camino: símbolo jacobeo desde el siglo XI; su origen exacto es incierto (UCM, ViveCamino).
- Sidra: se escancia para que el golpe contra el vaso libere el gas; el culín se toma enseguida (Turismo de Asturias,
  Maldita.es, eldiario.es).
- Guggenheim Bilbao: abrió el 18/10/1997, de Frank Gehry, fachada de titanio, piedra y vidrio; "efecto Bilbao".
- Cavern Club: los Beatles tocaron unas 292 veces entre 1961 y 1963 (las fuentes varían); cerró en 1973 y se
  reconstruyó en 1984 (la mayoría de las fuentes).
- John y Paul se conocieron el 6/7/1957 en la kermés de la iglesia de St Peter, en Woolton (History.com,
  Liverpool Museums).
- Penny Lane: calle real de Liverpool; la canción salió en febrero de 1967 junto con Strawberry Fields Forever, que
  toma el nombre de un hogar de niños del Ejército de Salvación cerca de la casa de John en Woolton.
- Pasaporte para el espacio Schengen: válido 3 meses después de la salida y emitido en los últimos 10 años
  (Reglamento UE 2016/399, art. 6; Your Europe).
- Norte de España: datos de la salida (5 bases de 3 noches, 6 regiones, hoteles 4 estrellas céntricos, 4 bodegas,
  8 comidas, Noche de Blanco, Bettina), tabla `salidas` de la web. El precio NO va en las piezas: su última
  verificación es del 28/10/2026.
- Viajar en Grupo: Bettina, Lic. en Turismo, 30 años de experiencia, Leg. 19725, grupos chicos, más noches por ciudad,
  hoteles bien ubicados (manual de marca).
"""

CONTACTO = "📲 El WhatsApp de Bettina está en el link de nuestro perfil."
NOTA = "\n\n———\nNota de producción (no copiar en Instagram):\n"
BASE = ["#viajarengrupo", "#viajesgrupales", "#agenciadeviajes"]
NORTE = BASE + ["#nortedeespaña", "#españa", "#viajaraespaña"]
BEATLES = BASE + ["#thebeatles", "#liverpool", "#beatlesexperience"]
TIPS = BASE + ["#tipsdeviaje", "#viajaraeuropa"]

CIERRE = {"modo": "cierre", "oscuro": True}


def adelanto(fecha, titulo_feed, foto, etiqueta="Hoy a las 19 en el feed"):
    """Historia de las 10:00 que adelanta el carrusel de la noche."""
    return {
        "id": f"{fecha}-historia-adelanto", "fecha": fecha, "hora": "10:00", "formato": "historias",
        "pilar": "destino", "tema": f"Adelanto: {titulo_feed}", "titulo": titulo_feed,
        "texto": "Adelanto del carrusel de la noche." + NOTA + "Se publica sola. A la noche, si quiere, Bettina "
                 "comparte el carrusel en historias desde el celular.",
        "laminas": [("historia", {"etiqueta": etiqueta, "titulo": titulo_feed, "foto": foto,
                                  "texto": "Deslizá el posteo esta noche.", "posicion": "abajo", "credito": True})],
    }


PIEZAS = [
    # ------------------------------------------------------------------ semana 1
    {
        "id": "2027-01-02-carrusel-valija", "fecha": "2027-01-02", "hora": "13:00", "formato": "carrusel",
        "pilar": "educativo", "tema": "Humor y tips de valija", "titulo": "Esta vez llevo poco",
        "texto": (
            "¿Te pasa? Decís \"esta vez llevo poco\"… y la valija no cierra 😅\n\n"
            "A todas nos pasó. Por eso te dejamos tres trucos que usamos en cada salida para viajar más livianas "
            "y disfrutar más.\n\n"
            "Guardá este posteo para tu próxima valija y contanos en los comentarios: ¿sos de las que llevan "
            "\"por las dudas\"?\n\n" + CONTACTO
        ),
        "hashtags": BASE + ["#valija", "#tipsdeviaje", "#humorviajero"],
        "laminas": [
            ("revista", {"modo": "meme", "arriba": "Lo que digo: «esta vez llevo poco».", "abajo": "Lo que llevo: la casa entera.",
                         "foto_arriba": "avion_b", "foto_abajo": None}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Armá por días,", "acento": "no por las dudas",
                         "texto": "Contá cuántos días son y combiná todo con dos o tres colores base."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Capas en vez de", "acento": "abrigos",
                         "texto": "Una campera liviana y algo de abrigo fino rinden más que un tapado."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "Dejá", "acento": "lugar",
                         "titulo_fin": "para la vuelta",
                         "texto": "Siempre volvemos con algo más: un recuerdo, un regalo, un vino."}),
            ("revista", CIERRE | {"etiqueta": "¿Viajamos juntas?", "titulo": "Vos poné las", "acento": "ganas",
                                  "texto": "Nosotras te acompañamos de principio a fin."}),
        ],
    },
    {
        "id": "2027-01-04-carrusel-norte-regiones", "fecha": "2027-01-04", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "espana", "tema": "Norte de España: 6 regiones en 5 bases",
        "titulo": "Seis regiones, cinco bases",
        "texto": (
            "Si te dijéramos que en mayo recorrés el norte de España sin hacer y deshacer la valija cada día… "
            "¿te sumás? 💚\n\n"
            "Así pensamos este viaje: cinco bases de tres noches para conocer Galicia, Asturias, Cantabria, "
            "el País Vasco, Navarra y La Rioja con calma, saboreando cada lugar.\n\n"
            "Salimos el 24 de mayo y volvemos el 10 de junio de 2027, y viajo con ustedes.\n\n"
            "USD 9.680 final por persona, sin sorpresas (Viajar en Grupo, Leg. 19725).\n\n"
            "Deslizá y elegí tu región favorita. Comentá NORTE y te mando el itinerario completo.\n\n"
            + CONTACTO
        ),
        "hashtags": NORTE,
        "nota": "Precio USD 9.680 final confirmado por Manuel el 23/12/2026 (vale 15 días: hasta el 07/01/2027). "
                "Si se reprograma después del 07/01, volver a confirmarlo antes de publicar.",
        "laminas": [
            ("revista", {"modo": "portada", "foto": "covadonga", "etiqueta": "Norte de España con los 5 sentidos",
                         "titulo": "Seis regiones,", "acento": "cinco bases"}),
            ("revista", {"modo": "foto", "foto": "santiago", "numero": "01", "titulo": "Galicia",
                         "texto": "Santiago de Compostela, la meta del Camino."}),
            ("revista", {"modo": "foto", "foto": "covadonga_b", "numero": "02", "titulo": "Asturias",
                         "texto": "Lagos de montaña y sidra escanciada."}),
            ("revista", {"modo": "foto", "foto": "santillana", "numero": "03", "titulo": "Cantabria",
                         "texto": "Pueblos de piedra que parecen detenidos en el tiempo."}),
            ("revista", {"modo": "foto", "foto": "gaztelugatxe", "numero": "04", "titulo": "País Vasco",
                         "texto": "Costa brava, pintxos y el Guggenheim."}),
            ("revista", {"modo": "dato", "numero": "05", "titulo": "Navarra",
                         "texto": "Pamplona y sus plazas."}),
            ("revista", {"modo": "foto", "foto": "rioja", "numero": "06", "titulo": "La Rioja",
                         "texto": "Viñedos y bodegas con degustación."}),
            ("revista", CIERRE | {"programa": "espana", "etiqueta": "24 de mayo al 10 de junio de 2027",
                                  "titulo": "¿Te", "acento": "sumás?", "dato": "USD 9.680", "tam_dato": 170,
                                  "texto": "Precio final por persona. Comentá NORTE y te mando el itinerario.<br><small>Viajar en Grupo · Leg. 19725</small>"}),
        ],
    },
    {
        "id": "2027-01-06-carrusel-concha", "fecha": "2027-01-06", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "destinos", "tema": "Curiosidad: la concha del Camino",
        "titulo": "¿Por qué una concha?",
        "texto": (
            "Seguro la viste en mochilas, mojones y hasta en el piso de Santiago 🐚 ¿Pero sabés por qué la concha "
            "es el símbolo del Camino?\n\n"
            "La verdad es que nadie lo sabe con certeza. Hay una leyenda, una explicación práctica y una certeza: "
            "desde hace casi mil años acompaña a los peregrinos.\n\n"
            "Deslizá y te contamos. Y si te gustaría llegar a Santiago, está en el recorrido de nuestro Norte de "
            "España: escribinos y te contamos más.\n\n" + CONTACTO
        ),
        "hashtags": BASE + ["#caminodesantiago", "#santiagodecompostela", "#galicia"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "santiago", "etiqueta": "Curiosidades del Camino",
                         "titulo": "¿Por qué la", "acento": "concha", "titulo_fin": "es el símbolo?"}),
            ("revista", {"modo": "dato", "dato": "s. XI", "titulo": "Desde la Edad Media",
                         "texto": "Desde el siglo XI la concha de vieira identifica a quienes peregrinan a Santiago."}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "La leyenda",
                         "texto": "Cuenta que un caballero salió del mar cubierto de conchas al paso de la barca que "
                                  "llevaba los restos del apóstol."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "La prueba",
                         "texto": "Se cree que los peregrinos la traían de la costa gallega para demostrar que "
                                  "habían llegado."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "El misterio",
                         "texto": "Su origen exacto sigue en discusión: hay quienes lo ubican antes del "
                                  "cristianismo."}),
            ("revista", CIERRE | {"etiqueta": "Santiago te espera", "titulo": "¿La buscamos", "acento": "juntas?",
                                  "texto": "Está en nuestro Norte de España 2027."}),
        ],
    },
    {
        "id": "2027-01-08-carrusel-razones", "fecha": "2027-01-08", "hora": "19:00", "formato": "carrusel",
        "pilar": "agencia", "tema": "Confianza: por qué viajar con nosotras", "titulo": "Cinco razones para viajar",
        "texto": (
            "¿Por qué viajar con Viajar en Grupo? Te contamos lo que nos hace distintas ✨\n\n"
            "Detrás de cada salida estoy yo, Bettina Schwartz: licenciada en Turismo, con 30 años de "
            "experiencia armando viajes. Y lo que más me importa es que viajes tranquila y acompañada.\n\n"
            "Por eso trabajamos con grupos chicos, más noches en cada ciudad y hoteles bien ubicados. "
            "Deslizá para conocer las cinco razones.\n\n"
            "Si tenés dudas, escribinos: te responde una persona, no un robot.\n\n" + CONTACTO
        ),
        "hashtags": BASE + ["#viajarsola", "#viajesacompañados", "#turismo"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "santillana", "etiqueta": "Viajar en Grupo",
                         "titulo": "¿Por qué viajar", "acento": "con nosotras?",
                         "texto": "Cinco razones que quizás no sabías."}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Una persona", "acento": "real",
                         "texto": "Bettina arma cada itinerario: licenciada en Turismo, 30 años de experiencia."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Grupos", "acento": "chicos",
                         "texto": "Para conocernos, charlar y no perder a nadie en el camino."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "Más noches", "acento": "por ciudad",
                         "texto": "Menos valijas y más tiempo para disfrutar cada lugar."}),
            ("revista", {"modo": "dato", "numero": "04", "titulo": "Hoteles", "acento": "bien ubicados",
                         "texto": "Para salir a caminar sin depender de nadie."}),
            ("revista", {"modo": "dato", "numero": "05", "titulo": "Agencia", "acento": "habilitada",
                         "texto": "Legajo 19725. Av. Congreso 2157, Buenos Aires."}),
            ("revista", CIERRE | {"etiqueta": "¿Tenés dudas?", "titulo": "Escribinos y", "acento": "charlamos",
                                  "texto": "Te responde una persona, no un robot."}),
        ],
    },
    {
        "id": "2027-01-10-post-meme-enero", "fecha": "2027-01-10", "hora": "13:00", "formato": "post",
        "pilar": "agencia", "tema": "Humor: el plan de 2027", "titulo": "Mi plan para 2027",
        "texto": (
            "Enero: el mes en que todas decimos \"este año me quedo tranquila\"… y terminamos mirando pasajes 😂\n\n"
            "Si ya estás soñando con tu próximo viaje, no lo dejes para después. Contanos en los comentarios a "
            "dónde te gustaría ir en 2027 y te ayudamos a armarlo.\n\n"
            "Y si no querés viajar sola, para eso estamos: salidas en grupo, acompañadas de principio a fin.\n\n"
            + CONTACTO
        ),
        "hashtags": BASE + ["#humorviajero", "#viajes2027", "#viajarsola"],
        "laminas": [
            ("revista", {"modo": "meme", "arriba": "Yo en diciembre: «el año que viene me quedo tranquila».",
                         "abajo": "Yo en enero:", "foto_arriba": None, "foto_abajo": "gaztelugatxe_b"}),
        ],
    },
    # ------------------------------------------------------------------ semana 2
    {
        "id": "2027-01-11-carrusel-1957", "fecha": "2027-01-11", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "beatles", "tema": "Beatles: el día que John conoció a Paul",
        "titulo": "El día que empezó todo",
        "texto": (
            "El 6 de julio de 1957, en una kermés de iglesia en Woolton, Liverpool, un chico de 15 años fue a "
            "escuchar a una banda de skiffle. El cantante tenía 16. Se llamaban Paul y John 🎸\n\n"
            "En 2027 se cumplen 70 años de ese encuentro, y lo vamos a celebrar en Liverpool con The Beatle "
            "Experience, de la mano de Alejandra Peñalva y Myrna Cappiello.\n\n"
            "Del 25 de agosto al 4 de septiembre de 2027. Escribinos y te mandamos el itinerario.\n\n" + CONTACTO
        ),
        "hashtags": BEATLES,
        "laminas": [
            ("revista", {"modo": "portada", "foto": "estatua", "etiqueta": "The Beatle Experience",
                         "titulo": "El día que", "acento": "John", "titulo_fin": "conoció a Paul"}),
            ("revista", {"modo": "dato", "dato": "1957", "titulo": "6 de julio",
                         "texto": "Kermés de la iglesia de St Peter, en Woolton, Liverpool."}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Los Quarrymen",
                         "texto": "John, de 16 años, tocaba con su banda de skiffle."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Un amigo en común",
                         "texto": "Ivan Vaughan los presentó ese mismo día."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "Paul, 15 años",
                         "texto": "Semanas después lo invitaron a sumarse a la banda."}),
            ("revista", {"modo": "dato", "dato": "70", "titulo": "años en 2027",
                         "texto": "Y vamos a estar en Liverpool para celebrarlo."}),
            ("revista", CIERRE | {"programa": "beatles", "etiqueta": "25 de agosto al 4 de septiembre de 2027",
                                  "titulo": "¿Venís a", "acento": "Liverpool?",
                                  "texto": "Escribinos y te mandamos el itinerario."}),
        ],
    },
    {
        "id": "2027-01-13-carrusel-vuelo", "fecha": "2027-01-13", "hora": "19:00", "formato": "carrusel",
        "pilar": "educativo", "tema": "Guía: sobrevivir a un vuelo largo", "titulo": "Guía para vuelos largos",
        "texto": (
            "Para llegar a Europa hay que pasar muchas horas arriba de un avión ✈️ Pero con un poco de "
            "preparación, se pasan mucho mejor.\n\n"
            "Estos son los consejos que les damos a nuestras pasajeras antes de cada salida. Deslizá, guardalo "
            "y mandáselo a tu compañera de viaje.\n\n"
            "¿Tenés algún truco propio? Dejalo en los comentarios, que nos encanta aprender.\n\n" + CONTACTO
        ),
        "hashtags": TIPS + ["#vuelolargo", "#consejosdeviaje"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "avion", "etiqueta": "Guía práctica",
                         "titulo": "Cómo sobrevivir a un", "acento": "vuelo largo"}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Ropa", "acento": "cómoda",
                         "texto": "En capas, con medias abrigadas y calzado que se saque fácil."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Tomá", "acento": "agua",
                         "texto": "El aire del avión es seco: llevá una botella vacía y llenala después del control."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "Movete", "acento": "cada tanto",
                         "texto": "Caminá por el pasillo y estirá las piernas."}),
            ("revista", {"modo": "dato", "numero": "04", "titulo": "Kit de", "acento": "mano",
                         "texto": "Remedios, cargador, abrigo y una muda, por si la valija se demora."}),
            ("revista", {"modo": "dato", "numero": "05", "titulo": "Dormí con", "acento": "el horario",
                         "texto": "Tratá de descansar en el horario de destino: el primer día se nota."}),
            ("revista", CIERRE | {"etiqueta": "Y al llegar…", "titulo": "Te", "acento": "esperamos",
                                  "texto": "Nadie llega sola a ningún lado."}),
        ],
    },
    {
        "id": "2027-01-15-carrusel-norte-incluye", "fecha": "2027-01-15", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "espana", "tema": "Norte de España: qué incluye",
        "titulo": "Qué incluye el Norte",
        "texto": (
            "Una de las preguntas que más me hacen: \"Bettina, ¿qué incluye el viaje?\" 🤍\n\n"
            "En Norte de España con los 5 sentidos tenés cinco bases de tres noches en hoteles 4 estrellas "
            "céntricos, cuatro bodegas con degustación, ocho comidas incluidas, una Noche de Blanco entre "
            "viñedos y mi acompañamiento durante todo el viaje.\n\n"
            "Del 24 de mayo al 10 de junio de 2027. Escribinos y te pasamos el itinerario día por día y el "
            "precio final, sin sorpresas.\n\n" + CONTACTO
        ),
        "hashtags": NORTE,
        "nota": "Incluye tomado de la tabla `salidas` de la web (norte-espana-2027). Sin precio: verificado por última "
                "vez el 28/10/2026.",
        "laminas": [
            ("revista", {"modo": "portada", "foto": "rioja", "etiqueta": "Norte de España con los 5 sentidos",
                         "titulo": "¿Qué", "acento": "incluye", "titulo_fin": "el viaje?"}),
            ("revista", {"modo": "foto", "foto": "santillana", "numero": "01", "titulo": "Cinco bases",
                         "texto": "Tres noches en cada una, en hoteles 4 estrellas céntricos."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Cuatro bodegas",
                         "texto": "Con degustación incluida."}),
            ("revista", {"modo": "foto", "foto": "pintxos", "numero": "03", "titulo": "Ocho comidas",
                         "texto": "Para probar lo mejor de cada región."}),
            ("revista", {"modo": "dato", "numero": "04", "titulo": "Noche de Blanco",
                         "texto": "Una noche especial entre viñedos."}),
            ("revista", {"modo": "dato", "numero": "05", "titulo": "Bettina", "acento": "con vos",
                         "texto": "Te acompaño de principio a fin."}),
            ("revista", CIERRE | {"programa": "espana", "etiqueta": "24 de mayo al 10 de junio de 2027",
                                  "titulo": "Precio", "acento": "final,", "titulo_fin": "sin sorpresas",
                                  "texto": "Escribinos y te lo pasamos."}),
        ],
    },
    {
        "id": "2027-01-17-carrusel-mitos", "fecha": "2027-01-17", "hora": "13:00", "formato": "carrusel",
        "pilar": "agencia", "tema": "Mitos de viajar en grupo", "titulo": "Mitos de viajar en grupo",
        "texto": (
            "\"Viajar en grupo es ir corriendo con un paraguas adelante\"… ¿seguro? 🙃\n\n"
            "Muchas de nuestras pasajeras llegaron con esas dudas y se fueron con amigas nuevas. Deslizá y "
            "derribamos cuatro mitos.\n\n"
            "Viajar en grupo no es perder libertad: es tener a alguien que se ocupa de los detalles mientras vos "
            "disfrutás, y compañía para compartir una cena, una charla o una foto.\n\n"
            "¿Tenés otra duda? Dejala en los comentarios y te respondemos.\n\n" + CONTACTO
        ),
        "hashtags": BASE + ["#viajarsola", "#viajesacompañados", "#mitos"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "pintxos", "etiqueta": "Mito o realidad",
                         "titulo": "Lo que te contaron de", "acento": "viajar en grupo"}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "«No voy a tener", "acento": "tiempo libre»",
                         "texto": "Mito. Con más noches por ciudad, hay ratos para vos."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "«No voy a conocer", "acento": "a nadie»",
                         "texto": "Mito. Muchas viajan solas y vuelven con amigas."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "«Es todo", "acento": "a las corridas»",
                         "texto": "Mito. Elegimos el ritmo para disfrutar, no para tachar lugares."}),
            ("revista", {"modo": "dato", "numero": "04", "titulo": "«Si pasa algo,", "acento": "estoy sola»",
                         "texto": "Mito. Siempre hay alguien de la agencia que responde."}),
            ("revista", CIERRE | {"etiqueta": "¿Y vos?", "titulo": "¿Cuál", "acento": "creías?",
                                  "texto": "Contanos en los comentarios."}),
        ],
    },
    # ------------------------------------------------------------------ semana 3
    {
        "id": "2027-01-18-carrusel-pennylane", "fecha": "2027-01-18", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "beatles", "tema": "Una canción, un lugar: Penny Lane y Strawberry Field",
        "titulo": "Una canción, un lugar",
        "texto": (
            "¿Sabías que Penny Lane y Strawberry Field existen de verdad? 🎶\n\n"
            "En febrero de 1967 los Beatles lanzaron dos canciones juntas sobre la Liverpool de su infancia: "
            "Penny Lane, de Paul, y Strawberry Fields Forever, de John. Las dos nacieron de lugares reales que "
            "todavía se pueden visitar.\n\n"
            "Deslizá y conocelos. Y si querés pararte ahí con nosotras, The Beatle Experience sale el 25 de "
            "agosto de 2027: escribinos y te mandamos el itinerario.\n\n" + CONTACTO
        ),
        "hashtags": BEATLES,
        "laminas": [
            ("revista", {"modo": "portada", "oscuro": True, "programa": "beatles", "etiqueta": "Una canción, un lugar",
                         "titulo": "Penny Lane", "acento": "existe", "tam": 150}),
            ("revista", {"modo": "foto", "foto": "pennylane"}),
            ("revista", {"modo": "dato", "dato": "1967", "titulo": "Dos canciones juntas",
                         "texto": "Penny Lane y Strawberry Fields Forever salieron en el mismo disco simple."}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Penny Lane",
                         "texto": "Una calle real de Liverpool que Paul recordaba de chico."}),
            ("revista", {"modo": "foto", "foto": "strawberry", "numero": "02", "titulo": "Strawberry Field",
                         "texto": "Un hogar de niños cerca de la casa de John, en Woolton."}),
            ("revista", CIERRE | {"programa": "beatles", "etiqueta": "The Beatle Experience",
                                  "titulo": "¿Las", "acento": "cantamos", "titulo_fin": "ahí?",
                                  "texto": "Del 25 de agosto al 4 de septiembre de 2027."}),
        ],
    },
    {
        "id": "2027-01-20-carrusel-sidra", "fecha": "2027-01-20", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "espana", "tema": "Curiosidad: por qué se escancia la sidra",
        "titulo": "¿Por qué tan alto?",
        "texto": (
            "Si alguna vez viste a alguien servir sidra con el brazo bien arriba, no es para lucirse 😄\n\n"
            "En Asturias la sidra se escancia: se tira desde lo alto para que golpee contra el borde del vaso. "
            "Ese golpe libera el gas y la vuelve espumosa por unos segundos. Por eso se sirve poquito, un culín, "
            "y se toma enseguida.\n\n"
            "Lo vas a vivir en nuestro Norte de España 2027. Escribinos y te contamos el recorrido.\n\n"
            + CONTACTO
        ),
        "hashtags": NORTE[:3] + ["#asturias", "#sidra", "#nortedeespaña"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "covadonga_b", "etiqueta": "Curiosidades del Norte",
                         "titulo": "¿Por qué la sidra se sirve", "acento": "tan alto?"}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Se", "acento": "escancia",
                         "texto": "Se tira desde lo alto para que golpee contra el borde del vaso."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "El golpe", "acento": "importa",
                         "texto": "Libera el gas y le da espuma por unos segundos."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "Un", "acento": "culín",
                         "texto": "Se sirve poquito y se toma enseguida, antes de que se vaya el gas."}),
            ("revista", {"modo": "foto", "foto": "covadonga", "numero": "04", "titulo": "Asturias",
                         "texto": "Una de las seis regiones de nuestro Norte de España."}),
            ("revista", CIERRE | {"programa": "espana", "etiqueta": "Norte de España 2027",
                                  "titulo": "¿Brindamos", "acento": "juntas?",
                                  "texto": "Escribinos y te contamos el recorrido."}),
        ],
    },
    {
        "id": "2027-01-22-carrusel-pasaporte", "fecha": "2027-01-22", "hora": "19:00", "formato": "carrusel",
        "pilar": "educativo", "tema": "Guía: el pasaporte para viajar a Europa", "titulo": "Mirá tu pasaporte hoy",
        "texto": (
            "Antes de soñar con Europa, hacé esto: buscá tu pasaporte y fijate dos fechas 🛂\n\n"
            "Para entrar al espacio Schengen, el pasaporte tiene que seguir vigente al menos tres meses después "
            "del día en que salís de Europa, y tiene que haber sido emitido en los últimos diez años.\n\n"
            "Si viajás en mayo, junio o agosto, este es el momento de revisarlo. Deslizá y guardá este posteo.\n\n"
            "¿Dudas? Escribinos y te ayudamos.\n\n" + CONTACTO
        ),
        "hashtags": TIPS + ["#pasaporte", "#schengen"],
        "nota": "Regla verificada el 22/12/2026: Reglamento (UE) 2016/399, art. 6, y Your Europe (europa.eu).",
        "laminas": [
            ("revista", {"modo": "portada", "foto": "pasaporte_osc", "etiqueta": "Guía práctica",
                         "titulo": "Mirá tu", "acento": "pasaporte", "titulo_fin": "hoy"}),
            ("revista", {"modo": "dato", "dato": "3", "titulo": "meses más",
                         "texto": "Tiene que seguir vigente tres meses después de tu salida de Europa."}),
            ("revista", {"modo": "dato", "dato": "10", "titulo": "años como máximo",
                         "texto": "Tiene que haber sido emitido en los últimos diez años."}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Hacé la", "acento": "cuenta",
                         "texto": "Si volvés el 10 de junio, tiene que vencer después del 10 de septiembre."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "No lo dejes para", "acento": "último momento",
                         "texto": "Sacar turno y esperar el pasaporte lleva tiempo."}),
            ("revista", CIERRE | {"etiqueta": "¿Tenés dudas?", "titulo": "Te", "acento": "ayudamos",
                                  "texto": "Escribinos y lo revisamos juntas."}),
        ],
    },
    {
        "id": "2027-01-24-post-meme-sola", "fecha": "2027-01-24", "hora": "13:00", "formato": "post",
        "pilar": "agencia", "tema": "Humor: viajar sola en grupo", "titulo": "Viajar sola, ¿sola?",
        "texto": (
            "Lo que una imagina antes de su primer viaje sola en grupo… y lo que pasa en realidad 😄\n\n"
            "Casi todas llegan con la misma duda: \"¿y si no conozco a nadie?\". Y casi todas vuelven con un "
            "grupo de WhatsApp nuevo y planes para el próximo viaje.\n\n"
            "Si tenés ganas de viajar y no tenés con quién, escribinos: te contamos cómo son nuestras salidas.\n\n"
            + CONTACTO
        ),
        "hashtags": BASE + ["#viajarsola", "#humorviajero", "#viajesacompañados"],
        "laminas": [
            ("revista", {"modo": "meme", "arriba": "Lo que imagino: viajar sola es estar sola.",
                         "abajo": "Lo que pasa:", "foto_arriba": "avion_b", "foto_abajo": "pintxos"}),
        ],
    },
    # ------------------------------------------------------------------ semana 4
    {
        "id": "2027-01-25-carrusel-guggenheim", "fecha": "2027-01-25", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "espana", "tema": "Curiosidad: el efecto Bilbao", "titulo": "El efecto Bilbao",
        "texto": (
            "¿Un museo puede cambiar una ciudad entera? En Bilbao, sí ✨\n\n"
            "El Museo Guggenheim abrió en octubre de 1997, diseñado por Frank Gehry, con una fachada de titanio, "
            "piedra y vidrio que parece moverse con la luz. Fue tan importante para la ciudad que en todo el mundo "
            "se habla del \"efecto Bilbao\".\n\n"
            "Lo visitamos en nuestro Norte de España 2027. Escribinos y te contamos el recorrido completo.\n\n"
            + CONTACTO
        ),
        "hashtags": NORTE[:3] + ["#bilbao", "#guggenheim", "#paisvasco"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "bilbao", "etiqueta": "Curiosidades del Norte",
                         "titulo": "El museo que cambió", "acento": "una ciudad"}),
            ("revista", {"modo": "dato", "dato": "1997", "titulo": "Abre el Guggenheim",
                         "texto": "El 18 de octubre, a orillas de la ría de Bilbao."}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Frank", "acento": "Gehry",
                         "texto": "El arquitecto que diseñó sus formas curvas."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Piel de", "acento": "titanio",
                         "texto": "Titanio, piedra y vidrio que cambian de color con la luz."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "El efecto", "acento": "Bilbao",
                         "texto": "Así se llama en el mundo al cambio que el museo trajo a la ciudad."}),
            ("revista", CIERRE | {"programa": "espana", "etiqueta": "Norte de España 2027",
                                  "titulo": "¿Lo", "acento": "conocemos", "titulo_fin": "juntas?",
                                  "texto": "Escribinos y te contamos el recorrido."}),
        ],
    },
    {
        "id": "2027-01-27-carrusel-cavern", "fecha": "2027-01-27", "hora": "19:00", "formato": "carrusel",
        "pilar": "destino", "programa": "beatles", "tema": "Beatles: el Cavern Club", "titulo": "La cueva de los Beatles",
        "texto": (
            "Un sótano en una calle angosta de Liverpool. Ahí empezó todo 🎸\n\n"
            "Entre 1961 y 1963 los Beatles tocaron en el Cavern Club cerca de 300 veces (la cifra más citada es "
            "292). El club original cerró en 1973 y se reconstruyó en 1984, casi en el mismo lugar, con ladrillos "
            "del edificio original.\n\n"
            "Lo vamos a vivir en The Beatle Experience, del 25 de agosto al 4 de septiembre de 2027, con "
            "Alejandra Peñalva y Myrna Cappiello. Escribinos y te mandamos el itinerario.\n\n" + CONTACTO
        ),
        "hashtags": BEATLES[:3] + ["#thebeatles", "#cavernclub", "#liverpool"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "cavern-luces", "etiqueta": "The Beatle Experience",
                         "titulo": "La cueva donde nacieron", "acento": "los Beatles"}),
            ("revista", {"modo": "dato", "dato": "292", "titulo": "veces",
                         "texto": "tocaron ahí entre 1961 y 1963, según la mayoría de las fuentes."}),
            ("revista", {"modo": "foto", "foto": "mathew-noche", "numero": "01", "titulo": "Mathew Street",
                         "texto": "La calle angosta donde está el club."}),
            ("revista", {"modo": "dato", "dato": "1984", "titulo": "Vuelve a abrir",
                         "texto": "Cerró en 1973 y se reconstruyó casi en el mismo lugar."}),
            ("revista", CIERRE | {"programa": "beatles", "etiqueta": "25 de agosto al 4 de septiembre de 2027",
                                  "titulo": "¿Bajamos a", "acento": "la cueva?",
                                  "texto": "Escribinos y te mandamos el itinerario."}),
        ],
    },
    {
        "id": "2027-01-29-carrusel-valija-norte", "fecha": "2027-01-29", "hora": "19:00", "formato": "carrusel",
        "pilar": "educativo", "programa": "espana", "tema": "Guía: qué llevar al norte de España",
        "titulo": "Valija para el Norte",
        "texto": (
            "El norte de España es verde por algo: el clima cambia rápido, y en un mismo día podés tener sol, "
            "viento y una lluvia finita 🌦️\n\n"
            "Por eso, para nuestro viaje de mayo y junio, te recomendamos armar la valija en capas. Deslizá y "
            "guardá esta lista.\n\n"
            "¿Ya te anotaste? Escribinos y te pasamos el itinerario completo.\n\n" + CONTACTO
        ),
        "hashtags": NORTE[:3] + ["#nortedeespaña", "#valija", "#tipsdeviaje"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "gaztelugatxe", "etiqueta": "Guía práctica",
                         "titulo": "Qué llevar al", "acento": "norte de España"}),
            ("revista", {"modo": "dato", "numero": "01", "titulo": "Capas", "acento": "livianas",
                         "texto": "Remeras, un buzo fino y una campera que puedas sacarte."}),
            ("revista", {"modo": "dato", "numero": "02", "titulo": "Algo para la", "acento": "lluvia",
                         "texto": "Un impermeable liviano o un paraguas plegable."}),
            ("revista", {"modo": "dato", "numero": "03", "titulo": "Calzado", "acento": "cómodo",
                         "texto": "Vas a caminar por cascos históricos con piedra y subidas."}),
            ("revista", {"modo": "dato", "numero": "04", "titulo": "Un look para la", "acento": "Noche de Blanco",
                         "texto": "Algo blanco y cómodo para la noche entre viñedos."}),
            ("revista", CIERRE | {"programa": "espana", "etiqueta": "24 de mayo al 10 de junio de 2027",
                                  "titulo": "¿Armamos la", "acento": "valija?",
                                  "texto": "Escribinos y te pasamos el itinerario."}),
        ],
    },
    {
        "id": "2027-01-31-post-pregunta", "fecha": "2027-01-31", "hora": "13:00", "formato": "post",
        "pilar": "agencia", "tema": "Cierre de enero: ¿a dónde vas en 2027?", "titulo": "¿A dónde vas?",
        "texto": (
            "Se fue enero… y la pregunta sigue en el aire: ¿a dónde vas en 2027? 🌍\n\n"
            "Este año tenemos dos viajes acompañados que armamos con mucho cariño: el Norte de España, del 24 de "
            "mayo al 10 de junio, y The Beatle Experience en Londres y Liverpool, del 25 de agosto al 4 de "
            "septiembre.\n\n"
            "Contanos en los comentarios cuál te tienta más, o escribinos y te ayudamos a elegir.\n\n" + CONTACTO
        ),
        "hashtags": BASE + ["#viajes2027", "#nortedeespaña", "#liverpool"],
        "laminas": [
            ("revista", {"modo": "portada", "foto": "concha", "etiqueta": "Se fue enero",
                         "titulo": "¿A dónde vas en", "acento": "2027?",
                         "texto": "Contanos en los comentarios."}),
        ],
    },
]

# ---------------------------------------------------------------- historias de las 10:00 (L, M y V: adelanto)
for p in list(PIEZAS):
    if p["hora"] == "19:00" and p["formato"] == "carrusel":
        portada = p["laminas"][0][1]
        titulo = " ".join(x for x in (portada.get("titulo"), portada.get("acento"), portada.get("titulo_fin")) if x)
        foto = next(d["foto"] for _, d in p["laminas"] if d.get("foto"))
        PIEZAS.append(adelanto(p["fecha"], titulo, foto))

# ---------------------------------------------------------------- historias martes (frase) y jueves (tip)
FRASES = {
    "2027-01-05": "Este año, que el viaje no quede para el año que viene.",
    "2027-01-12": "Los lugares se recuerdan. Las compañeras de viaje, también.",
    "2027-01-19": "Viajar sola no es lo mismo que estar sola.",
    "2027-01-26": "Elegí un destino. Del resto nos ocupamos juntas.",
}
for fecha, frase in FRASES.items():
    PIEZAS.append({
        "id": f"{fecha}-historia-frase", "fecha": fecha, "hora": "10:00", "formato": "historias",
        "pilar": "agencia", "tema": "Frase de marca", "titulo": frase, "texto": frase,
        "laminas": [("historia_frase", {"frase": frase, "tam": 134 if len(frase) < 50 else 112})],
    })

TIPS_JUEVES = {
    "2027-01-07": ("Tip del jueves", "Sacale foto a tu pasaporte", "Y guardala en el mail: si lo perdés, ayuda mucho.", "pasaporte_osc"),
    "2027-01-14": ("Tip del jueves", "Avisá a tu banco", "Antes de viajar, para que no te bloqueen la tarjeta.", "avion"),
    "2027-01-21": ("Tip del jueves", "Un candado chico", "Para la valija y para el locker del hotel.", "avion_b"),
    "2027-01-28": ("Tip del jueves", "Llevá un adaptador", "En España el enchufe es distinto al nuestro.", "santiago"),
}
for fecha, (etq, tit, txt, foto) in TIPS_JUEVES.items():
    PIEZAS.append({
        "id": f"{fecha}-historia-tip", "fecha": fecha, "hora": "10:00", "formato": "historias",
        "pilar": "educativo", "tema": f"Tip: {tit}", "titulo": tit, "texto": txt,
        "laminas": [("historia", {"etiqueta": etq, "titulo": tit, "texto": txt, "foto": foto,
                                  "posicion": "abajo", "credito": True})],
    })

# ---------------------------------------------------------------- LinkedIn de Bettina (martes 09:00)
LI = "\n\n#viajarengrupo #turismo #viajes"
LINKEDIN = [
    ("2027-01-05", "Por qué cinco bases de tres noches", "Viajar con calma",
     "Cuando armamos Norte de España con los 5 sentidos, la primera decisión no fue el destino: fue el ritmo.\n\n"
     "En vez de cambiar de hotel cada día, elegimos cinco bases de tres noches. Parece un detalle de logística, "
     "pero cambia el viaje entero: menos valijas, menos madrugones y más tiempo para caminar, sentarse en una "
     "plaza y conocer cada lugar de verdad.\n\n"
     "Después de 30 años en turismo, sigo convencida de que un buen itinerario no se mide por la cantidad de "
     "ciudades, sino por lo que te llevás de cada una.\n\n"
     "Salimos el 24 de mayo de 2027. Si querés conocer el itinerario, escribime." + LI),
    ("2027-01-12", "Lo que aprendí en 30 años de viajes", "El oficio",
     "Treinta años organizando viajes me enseñaron algo que no está en ningún folleto: la gente no recuerda "
     "el hotel ni el horario del tren. Recuerda cómo se sintió.\n\n"
     "Por eso, en cada salida grupal, lo más importante para mí es que nadie se sienta sola. Que haya una "
     "persona real que responda, que conozca a cada pasajera por su nombre y que esté cuando algo no sale como "
     "estaba previsto.\n\n"
     "El turismo cambió muchísimo, y va a seguir cambiando. Pero ese acompañamiento sigue siendo el corazón "
     "de nuestro trabajo.\n\n"
     "¿Qué es lo que más valorás cuando viajás en grupo?" + LI),
    ("2027-01-19", "Viajar a Europa en 2027: qué cambia", "Actualidad del sector",
     "Para quienes trabajamos con viajes a Europa, 2027 trae cambios que conviene explicar con tiempo.\n\n"
     "Desde abril de 2026 funciona el EES, el sistema de entradas y salidas de la Unión Europea: el pasaporte ya "
     "no se sella y, la primera vez, se registran huellas y foto. Y se viene el ETIAS, una autorización online "
     "que costará 20 euros; la Unión Europea va a anunciar su fecha de inicio con al menos seis meses de aviso.\n\n"
     "Además, el pasaporte tiene que estar vigente tres meses después de la salida y haber sido emitido en los "
     "últimos diez años.\n\n"
     "Contarlo con claridad es parte de acompañar a nuestros pasajeros." + LI),
    ("2027-01-26", "70 años de un encuentro", "Turismo y cultura",
     "El 6 de julio de 1957, en una kermés de Woolton, Liverpool, John Lennon y Paul McCartney se conocieron. "
     "En 2027 se cumplen 70 años.\n\n"
     "Con esa excusa armamos The Beatle Experience, un viaje de Londres a Liverpool del 25 de agosto al 4 de "
     "septiembre de 2027, acompañado por Alejandra Peñalva y Myrna Cappiello.\n\n"
     "Me gusta pensar el turismo así: un viaje con una historia detrás, que se disfruta más porque se entiende "
     "mejor. No es solo ver lugares: es saber por qué importan.\n\n"
     "Si te interesa el itinerario, escribime." + LI),
]
for fecha, titulo, etiqueta, texto in LINKEDIN:
    PIEZAS.append({
        "id": f"{fecha}-linkedin-bettina", "fecha": fecha, "hora": "09:00", "formato": "LinkedIn · Bettina",
        "pilar": "agencia", "tema": titulo, "titulo": titulo, "texto": texto, "hashtags": [],
        "laminas": [("lamina_linkedin", {"etiqueta": etiqueta, "titulo": titulo, "oscuro": True,
                                         "firma": "Bettina Schwartz · Viajar en Grupo"})],
    })
