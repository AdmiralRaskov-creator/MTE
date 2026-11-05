"""Banco de ítems del test de listening (MCER A1-C2).

Fuente única de verdad: el generador de audio y la página leen de aquí.

Campos de cada clip
  id, level        identificador y nivel MCER
  context          frase de situación (en español) que se ve antes de escuchar
  turns            intervenciones: spk (etiqueta en la transcripción), v (voz Kokoro),
                   text (transcripción) y tts opcional (texto con fonemas forzados)
  questions        q, opts, ans (índice correcto), ordered (no barajar opciones),
                   skill (detalle | global | actitud | implicito), key (frase clave
                   literal del audio, para resaltarla en la revisión), why (explicación)

Voces: af_/am_ = inglés americano (mujer/hombre); bf_/bm_ = inglés británico.
"""

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]

# Ritmo objetivo por nivel: palabras por minuto del clip completo (pausas incluidas),
# pausas (segundos) entre frases y entre turnos, y velocidad máxima de síntesis
# (en A1-A2 se prioriza la articulación lenta aunque el clip quede algo más lento).
PACE = {
    "A1": {"wpm": 108, "sent_pause": 1.00, "turn_pause": 1.10, "max_speed": 0.88},
    "A2": {"wpm": 128, "sent_pause": 0.60, "turn_pause": 0.75, "max_speed": 0.95},
    "B1": {"wpm": 150, "sent_pause": 0.34, "turn_pause": 0.50},
    "B2": {"wpm": 166, "sent_pause": 0.26, "turn_pause": 0.38},
    "C1": {"wpm": 181, "sent_pause": 0.20, "turn_pause": 0.28},
    "C2": {"wpm": 196, "sent_pause": 0.13, "turn_pause": 0.18},
}

SOUND_CHECK = {
    "id": "sound-check",
    "v": "af_heart",
    "text": "This is a sound check. If you can hear this clearly, set the volume to a comfortable level, and you're ready to begin.",
}

CLIPS = [
    # ------------------------------------------------------------------ A1
    {
        "id": "a1-1", "level": "A1",
        "context": "Anna habla de su clase de inglés.",
        "turns": [
            {"spk": "Anna", "v": "bf_emma",
             "text": "Hello, I'm Anna. My English class is on Mondays. It starts at half past nine."},
        ],
        "questions": [{
            "q": "¿A qué hora empieza la clase de Anna?",
            "opts": ["8:30", "9:00", "9:30", "10:30"], "ans": 2, "ordered": True,
            "skill": "detalle", "key": "half past nine",
            "why": "«Half past nine» significa «las nueve y media» (9:30): «half past» + hora = «y media». No es «media hora antes de las nueve», que sería 8:30.",
        }],
    },
    {
        "id": "a1-2", "level": "A1",
        "context": "Un cliente pregunta un precio en una cafetería.",
        "turns": [
            {"spk": "Cliente", "v": "am_michael", "text": "Excuse me. How much is the chocolate cake?"},
            {"spk": "Camarera", "v": "af_bella", "text": "The chocolate cake? It's three dollars and fifty cents."},
        ],
        "questions": [{
            "q": "¿Cuánto cuesta la tarta de chocolate?",
            "opts": ["$3.15", "$3.50", "$13.15", "$13.50"], "ans": 1, "ordered": True,
            "skill": "detalle", "key": "three dollars and fifty cents",
            "why": "Dice «three dollars and fifty cents» = 3,50 $. Dos pares que se confunden mucho: «fifty» (50, acento al principio: FIF-ty) frente a «fifteen» (15, acento al final: fif-TEEN), y «three» (3) frente a «thirteen» (13).",
        }],
    },
    {
        "id": "a1-3", "level": "A1",
        "context": "En una recepción, una mujer deletrea su apellido.",
        "turns": [
            {"spk": "Recepcionista", "v": "am_puck", "text": "Good morning. What's your last name, please?"},
            {"spk": "Mujer", "v": "af_heart", "text": "It's Hale. H, A, L, E.",
             "tts": "It's Hale. [H](/ˈAʧ/), [A](/ˈA/), [L](/ˈɛl/), [E](/ˈi/)."},
        ],
        "questions": [{
            "q": "¿Cómo se escribe su apellido?",
            "opts": ["HALE", "HELE", "HELI", "HALI"], "ans": 0,
            "skill": "detalle", "key": "H, A, L, E",
            "why": "En inglés la letra A se pronuncia /ei/ y la E se pronuncia /i:/, como nuestra «i». Por eso lo que suena «ei» es una A y lo que suena «i» es una E: H-A-L-E. Es una de las confusiones más típicas de los hispanohablantes al deletrear.",
        }],
    },
    {
        "id": "a1-4", "level": "A1",
        "context": "Un chico invita a sus amigos a su cumpleaños.",
        "turns": [
            {"spk": "Chico", "v": "bm_george", "text": "My birthday party is on Saturday, the twelfth of May. Please come!"},
        ],
        "questions": [{
            "q": "¿Cuándo es la fiesta?",
            "opts": ["Sábado 12 de mayo", "Sábado 20 de mayo", "Domingo 12 de mayo", "Sábado 12 de marzo"], "ans": 0,
            "skill": "detalle", "key": "Saturday, the twelfth of May",
            "why": "«Saturday» = sábado (domingo es «Sunday»). «The twelfth» = el 12 (el 20 sería «the twentieth»). «May» = mayo (marzo es «March»).",
        }],
    },
    {
        "id": "a1-5", "level": "A1",
        "context": "Una mujer enseña una foto de su familia.",
        "turns": [
            {"spk": "Mujer", "v": "af_sarah",
             "text": "This is a photo of my family. My mother is a teacher, and my father is a taxi driver. And this is my sister, Emma. She's a nurse."},
        ],
        "questions": [{
            "q": "¿En qué trabaja Emma?",
            "opts": ["Es profesora", "Es enfermera", "Es taxista", "Es médica"], "ans": 1,
            "skill": "detalle", "key": "She's a nurse",
            "why": "«Nurse» = enfermera. «Teacher» (profesora) es la madre y «taxi driver» (taxista) es el padre: hay que seguir de quién se habla en cada frase. Médica sería «doctor».",
        }],
    },
    {
        "id": "a1-6", "level": "A1",
        "context": "Un hombre pregunta por un lugar en la calle.",
        "turns": [
            {"spk": "Hombre", "v": "bm_fable", "text": "Excuse me. Where is the bank?"},
            {"spk": "Mujer", "v": "bf_isabella", "text": "The bank? It's next to the supermarket, opposite the park."},
        ],
        "questions": [{
            "q": "¿Dónde está el banco?",
            "opts": ["Al lado del supermercado, enfrente del parque", "Al lado del parque, enfrente del supermercado",
                     "Detrás del supermercado, cerca del parque", "Dentro del supermercado"], "ans": 0,
            "skill": "detalle", "key": "next to the supermarket, opposite the park",
            "why": "«Next to» = al lado de; «opposite» = enfrente de. El banco está al lado del supermercado y enfrente del parque.",
        }],
    },
    # ------------------------------------------------------------------ A2
    {
        "id": "a2-1", "level": "A2",
        "context": "Una mujer compra un billete de tren.",
        "turns": [
            {"spk": "Mujer", "v": "bf_emma", "text": "Hello. A ticket to Oxford, please. When's the next train?"},
            {"spk": "Empleado", "v": "bm_george",
             "text": "There's one at ten fifteen, but it's a slow train. It stops at every station. The fast train leaves at ten forty and gets to Oxford at eleven thirty."},
            {"spk": "Mujer", "v": "bf_emma", "text": "OK, I'll take the fast one, please."},
        ],
        "questions": [{
            "q": "¿A qué hora sale el tren que elige la mujer?",
            "opts": ["10:15", "10:40", "11:30", "11:40"], "ans": 1, "ordered": True,
            "skill": "detalle", "key": "The fast train leaves at ten forty",
            "why": "Elige «the fast one» (el rápido), que sale «at ten forty» (10:40). Las 10:15 es el tren lento y las 11:30 es la hora de llegada («gets to Oxford»), no la de salida.",
        }],
    },
    {
        "id": "a2-2", "level": "A2",
        "context": "Un hombre compra fruta en un mercado.",
        "turns": [
            {"spk": "Hombre", "v": "bm_fable", "text": "Hi. How much are the apples?"},
            {"spk": "Vendedora", "v": "bf_emma", "text": "They're two pounds a kilo. And the oranges are one pound fifty a kilo."},
            {"spk": "Hombre", "v": "bm_fable", "text": "OK. Two kilos of apples, please. No oranges today, thanks."},
        ],
        "questions": [{
            "q": "¿Cuánto paga el hombre en total?",
            "opts": ["£2.00", "£3.50", "£4.00", "£5.50"], "ans": 2, "ordered": True,
            "skill": "detalle", "key": "Two kilos of apples",
            "why": "Las manzanas cuestan «two pounds a kilo» (2 £ el kilo) y pide «two kilos»: 2 × 2 = 4 £. No compra naranjas («No oranges today»), así que 3,50 £ y 5,50 £ no encajan.",
        }],
    },
    {
        "id": "a2-3", "level": "A2",
        "context": "Dos amigos intentan quedar por teléfono.",
        "turns": [
            {"spk": "Mujer", "v": "af_heart", "text": "Hi, Mark! Are we still meeting on Thursday?"},
            {"spk": "Mark", "v": "am_puck", "text": "Oh, sorry. I can't on Thursday. I have to work late. What about Friday?"},
            {"spk": "Mujer", "v": "af_heart", "text": "Friday is difficult for me. Can we meet on Saturday morning?"},
            {"spk": "Mark", "v": "am_puck", "text": "Saturday morning is perfect. See you then!"},
        ],
        "questions": [{
            "q": "¿Cuándo van a quedar finalmente?",
            "opts": ["El jueves", "El viernes", "El sábado por la mañana", "El sábado por la tarde"], "ans": 2, "ordered": True,
            "skill": "detalle", "key": "Saturday morning is perfect",
            "why": "El jueves Mark trabaja hasta tarde y el viernes a ella no le va bien. Al final confirman «Saturday morning» (sábado por la mañana). En este tipo de diálogos la respuesta suele estar en lo que se confirma al final.",
        }],
    },
    {
        "id": "a2-4", "level": "A2",
        "context": "Un turista pregunta cómo llegar a un sitio.",
        "turns": [
            {"spk": "Turista", "v": "bm_george", "text": "Excuse me. How do I get to the post office?"},
            {"spk": "Mujer", "v": "bf_isabella",
             "text": "Go straight on, then take the second street on the left. The post office is on the right, just after the bank."},
        ],
        "questions": [{
            "q": "¿Cómo se llega a la oficina de correos?",
            "opts": ["Segunda calle a la izquierda; está a la derecha, justo después del banco",
                     "Segunda calle a la derecha; está a la izquierda, justo antes del banco",
                     "Primera calle a la izquierda; está a la derecha, al lado del banco",
                     "Segunda calle a la izquierda; está a la izquierda, enfrente del banco"], "ans": 0,
            "skill": "detalle", "key": "take the second street on the left",
            "why": "«Take the second street on the left» = la segunda calle a la izquierda. «On the right, just after the bank» = a la derecha, justo después del banco. Hay que retener dos datos seguidos: la dirección y la posición.",
        }],
    },
    {
        "id": "a2-5", "level": "A2",
        "context": "Lisa deja un mensaje de voz a Tom.",
        "turns": [
            {"spk": "Lisa", "v": "af_sarah",
             "text": "Hi Tom, it's Lisa. I'm calling about the movie tonight. It starts at eight, so let's meet at the café at seven thirty. Oh, and can you bring my umbrella? I left it in your car. See you later!"},
        ],
        "questions": [{
            "q": "¿Qué le pide Lisa a Tom?",
            "opts": ["Que compre las entradas", "Que le lleve su paraguas", "Que pase a recogerla en coche", "Que llegue al cine a las ocho"], "ans": 1,
            "skill": "global", "key": "can you bring my umbrella?",
            "why": "«Can you bring my umbrella?» = ¿puedes traerme el paraguas? Menciona el coche («I left it in your car») y las ocho («It starts at eight»), pero no le pide nada de eso: quedan en la cafetería a las siete y media.",
        }],
    },
    {
        "id": "a2-6", "level": "A2",
        "context": "Dos amigos hablan del tiempo por teléfono.",
        "turns": [
            {"spk": "Hombre", "v": "am_fenrir", "text": "Hi, Sarah! How's the weather in Chicago today?"},
            {"spk": "Sarah", "v": "af_bella",
             "text": "Well, this morning it was sunny and warm, but now it's cloudy and quite cold. I think it's going to rain tonight."},
        ],
        "questions": [{
            "q": "¿Qué tiempo hace en Chicago en este momento?",
            "opts": ["Soleado y templado", "Nublado y bastante frío", "Está lloviendo", "Nublado pero caluroso"], "ans": 1,
            "skill": "detalle", "key": "now it's cloudy and quite cold",
            "why": "Hay que fijarse en los tiempos verbales: «this morning it was sunny» (pasado), «now it's cloudy and quite cold» (ahora) y «it's going to rain» (futuro). En este momento está nublado y hace bastante frío.",
        }],
    },
    # ------------------------------------------------------------------ B1
    {
        "id": "b1-1", "level": "B1",
        "context": "Aviso por megafonía en una estación de tren británica.",
        "turns": [
            {"spk": "Megafonía", "v": "bf_emma",
             "text": "Attention, please. This is an announcement for passengers travelling to Manchester. The twelve fifteen service to Manchester Piccadilly will now depart from platform six, not platform two as shown on the departure board. This train is running approximately twenty minutes late because of a signal problem near Birmingham. Passengers for Stockport should change at Crewe and take the connecting service. We apologise for any inconvenience."},
        ],
        "questions": [
            {
                "q": "¿De qué andén saldrá el tren a Manchester?",
                "opts": ["Andén 2", "Andén 6", "Andén 12", "Andén 15"], "ans": 1, "ordered": True,
                "skill": "detalle", "key": "will now depart from platform six, not platform two",
                "why": "«Will now depart from platform six, not platform two» = ahora saldrá del andén 6, no del 2. El 12 y el 15 vienen de la hora del tren («the twelve fifteen service» = el tren de las 12:15).",
            },
            {
                "q": "¿Qué deben hacer los pasajeros que van a Stockport?",
                "opts": ["Cambiar de tren en Crewe", "Cambiar de tren en Birmingham", "Esperar en el andén 2", "Esperar al siguiente tren directo"], "ans": 0,
                "skill": "detalle", "key": "Passengers for Stockport should change at Crewe",
                "why": "«Passengers for Stockport should change at Crewe and take the connecting service» = deben hacer transbordo en Crewe y tomar el tren de enlace. Birmingham solo aparece como el lugar del problema de señalización.",
            },
        ],
    },
    {
        "id": "b1-2", "level": "B1",
        "context": "Dos amigos hablan de un viaje a Lisboa.",
        "turns": [
            {"spk": "Mujer", "v": "af_heart", "text": "So, how was your trip to Lisbon?"},
            {"spk": "Hombre", "v": "am_michael",
             "text": "Really good, thanks. The weather was great and the food was amazing. The only problem was the hotel. It looked lovely in the photos, but it was really noisy at night because it was right above a bar. We hardly slept for the first two nights."},
            {"spk": "Mujer", "v": "af_heart", "text": "Oh no! Did you complain?"},
            {"spk": "Hombre", "v": "am_michael",
             "text": "We did, and they moved us to a quieter room on the third night, which was nice of them. But next time I'll read the reviews more carefully before I book anything."},
        ],
        "questions": [
            {
                "q": "¿Cuál fue el principal problema del viaje?",
                "opts": ["El tiempo", "La comida", "El ruido por la noche en el hotel", "El trato del personal del hotel"], "ans": 2,
                "skill": "global", "key": "it was really noisy at night",
                "why": "«The only problem was the hotel… it was really noisy at night because it was right above a bar». El tiempo y la comida fueron buenos, y el personal los ayudó: los cambiaron de habitación («which was nice of them»).",
            },
            {
                "q": "¿Qué hará la próxima vez?",
                "opts": ["Buscar un hotel lejos de los bares", "Leer con más atención las opiniones antes de reservar",
                         "Quejarse desde la primera noche", "Fijarse mejor en las fotos del hotel"], "ans": 1,
                "skill": "detalle", "key": "next time I'll read the reviews more carefully",
                "why": "«Next time I'll read the reviews more carefully before I book anything». «Reviews» = opiniones o reseñas. Las fotos y la queja aparecen en el audio, pero no son lo que dice que hará.",
            },
        ],
    },
    {
        "id": "b1-3", "level": "B1",
        "context": "David deja un mensaje de voz a su compañera Sarah.",
        "turns": [
            {"spk": "David", "v": "bm_george",
             "text": "Hi Sarah, it's David from the office. I'm afraid there's a change of plan for tomorrow. The meeting with the clients was supposed to be at ten, but they've asked to move it to the afternoon, so it'll be at two o'clock instead. Could you send them the updated report before lunch? Don't worry about printing copies. I'll do that myself. Thanks, see you tomorrow."},
        ],
        "questions": [{
            "q": "¿Qué tiene que hacer Sarah?",
            "opts": ["Imprimir copias del informe", "Enviar el informe actualizado antes de comer",
                     "Llamar a los clientes para cambiar la hora", "Estar en la oficina a las diez"], "ans": 1,
            "skill": "detalle", "key": "Could you send them the updated report before lunch?",
            "why": "La petición es «Could you send them the updated report before lunch?». Las copias las imprime él («I'll do that myself»), la reunión ya no es a las diez sino a las dos, y fueron los clientes quienes pidieron el cambio.",
        }],
    },
    {
        "id": "b1-4", "level": "B1",
        "context": "Una mujer recuerda una experiencia de su juventud.",
        "turns": [
            {"spk": "Mujer", "v": "af_bella",
             "text": "When I was nineteen, I spent a summer working on a farm in New Zealand. I'd never done any physical work before, and the first week was really hard. I was tired all the time, and honestly, I wanted to go home. But slowly I got used to it, and I made some great friends. By the end of the summer, I didn't want to leave. I think that experience taught me that most difficult things get easier if you just keep going.",
             "tts": "When I was nineteen, I spent a summer working on a farm in New Zealand. I'd never done any physical work before, and the first week was really hard. I was tired all the time, and honestly, I wanted to go home. But slowly I got [used](/jˈust/) to it, and I made some great friends. By the end of the summer, I didn't want to leave. I think that experience taught me that most difficult things get easier if you just keep going."},
        ],
        "questions": [{
            "q": "¿Cuál es la idea principal de lo que cuenta?",
            "opts": ["Trabajar en una granja es más duro de lo que parece", "Nueva Zelanda es un buen lugar para hacer amigos",
                     "Las cosas difíciles se vuelven más fáciles si no te rindes", "Es mejor no viajar solo cuando eres joven"], "ans": 2,
            "skill": "global", "key": "most difficult things get easier if you just keep going",
            "why": "La conclusión llega al final: «most difficult things get easier if you just keep going». Las otras opciones recogen detalles que se mencionan (la granja, los amigos), pero no son el mensaje principal.",
        }],
    },
    # ------------------------------------------------------------------ B2
    {
        "id": "b2-1", "level": "B2",
        "context": "Entrevista de radio con una especialista en sueño.",
        "turns": [
            {"spk": "Presentador", "v": "bm_george",
             "text": "Today we're talking about sleep with Dr Helen Ward. Helen, we often hear that everyone needs eight hours a night. Is that actually true?",
             "tts": "Today we're talking about sleep with Doctor Helen Ward. Helen, we often hear that everyone needs eight hours a night. Is that actually true?"},
            {"spk": "Dra. Ward", "v": "bf_emma",
             "text": "Well, it's a useful guideline, but it's a bit of a myth that there's one magic number. Most adults need somewhere between seven and nine hours, and that varies quite a lot from person to person. What matters just as much is consistency. If you sleep six hours during the week and then ten hours at the weekend, your body clock never really settles."},
            {"spk": "Presentador", "v": "bm_george", "text": "So catching up at the weekend doesn't work?"},
            {"spk": "Dra. Ward", "v": "bf_emma",
             "text": "It helps a little, but it's not a real solution. It's a bit like skipping meals all week and then having an enormous lunch on Sunday. You're not really making up for what you missed."},
        ],
        "questions": [
            {
                "q": "Según la doctora, ¿qué es tan importante como el número de horas?",
                "opts": ["Dormir exactamente ocho horas", "Mantener un horario de sueño regular",
                         "Dormir más el fin de semana", "No comer mucho antes de acostarse"], "ans": 1,
                "skill": "detalle", "key": "What matters just as much is consistency",
                "why": "«What matters just as much is consistency» = lo que importa igual es la regularidad. Lo ilustra con el caso de dormir seis horas entre semana y diez el fin de semana. Las «ocho horas» las presenta como un mito.",
            },
            {
                "q": "¿Para qué usa la doctora el ejemplo de las comidas?",
                "opts": ["Para explicar que la dieta influye en el sueño",
                         "Para mostrar que dormir mucho el fin de semana no compensa lo perdido",
                         "Para recomendar comidas ligeras los domingos",
                         "Para decir que el cuerpo necesita más descanso el fin de semana"], "ans": 1,
                "skill": "implicito", "key": "You're not really making up for what you missed",
                "why": "Es una analogía: saltarse comidas toda la semana y darse un atracón el domingo no compensa, igual que dormir de más el fin de semana. «Making up for» = compensar. En B2 se pide entender para qué sirve un ejemplo, no solo de qué habla.",
            },
        ],
    },
    {
        "id": "b2-2", "level": "B2",
        "context": "Dos compañeros comentan una nueva norma de su empresa.",
        "turns": [
            {"spk": "Hombre", "v": "am_michael",
             "text": "Have you heard? Management wants everyone back in the office three days a week from next month."},
            {"spk": "Mujer", "v": "af_heart",
             "text": "Yeah, I saw the email. Honestly, I'm not as against it as I thought I'd be. I miss bouncing ideas off people, and some meetings just work better face to face."},
            {"spk": "Hombre", "v": "am_michael",
             "text": "Sure, but three days? My commute is over an hour each way. That's basically an extra working day every week, and nobody's paying me for it."},
            {"spk": "Mujer", "v": "af_heart",
             "text": "That's fair. I suppose it would make more sense if each team could choose its own days. Then at least the office days would actually be useful, instead of everyone sitting on video calls at their desks."},
            {"spk": "Hombre", "v": "am_michael",
             "text": "Exactly. And what really gets me is that nobody has explained why. It feels like they made the rule first, and they'll think of a reason later."},
        ],
        "questions": [
            {
                "q": "¿Qué actitud tiene la mujer ante la nueva norma?",
                "opts": ["Está totalmente en contra porque prefiere trabajar desde casa",
                         "No le parece tan mal, aunque cree que podría organizarse mejor",
                         "Le entusiasma y le gustaría ir a la oficina todos los días",
                         "Le da igual porque vive cerca de la oficina"], "ans": 1,
                "skill": "actitud", "key": "I'm not as against it as I thought I'd be",
                "why": "«I'm not as against it as I thought I'd be» = no estoy tan en contra como pensaba. Echa de menos trabajar cara a cara, pero propone que cada equipo elija sus días: una actitud matizada, ni entusiasmo ni rechazo.",
            },
            {
                "q": "¿Qué es lo que más le molesta al hombre?",
                "opts": ["Perder tanto tiempo en el transporte", "Que nadie haya explicado el motivo de la decisión",
                         "Tener que hacer videollamadas desde la oficina", "Que le hayan bajado el sueldo"], "ans": 1,
                "skill": "actitud", "key": "what really gets me is that nobody has explained why",
                "why": "Se queja del trayecto, pero marca lo peor con «what really gets me is…» (lo que de verdad me saca de quicio es…): «nobody has explained why». Detectar estos marcadores de énfasis es clave en B2. Tampoco dice que le bajen el sueldo, sino que nadie le paga ese tiempo extra.",
            },
        ],
    },
    {
        "id": "b2-3", "level": "B2",
        "context": "Fragmento de una charla sobre el tráfico en las ciudades.",
        "turns": [
            {"spk": "Conferenciante", "v": "bm_fable",
             "text": "Let me start with a simple question. Why do so many cities still build more roads to solve their traffic problems? It seems logical. More lanes should mean more space for cars, and therefore less traffic. However, research over the last fifty years shows something rather surprising. When a city adds new lanes, traffic usually improves for a while, but within a few years it's just as bad as before. This is known as induced demand. Basically, when driving becomes easier, people drive more. They make trips they wouldn't have made before, or they take the car instead of the bus. So the new space simply fills up again. Now, this doesn't mean that new roads are never useful. But it does suggest that if a city really wants less traffic, it needs to make the alternatives, like public transport and cycling, more attractive."},
        ],
        "questions": [
            {
                "q": "¿Cuál es la idea principal de la charla?",
                "opts": ["Las ciudades deberían dejar de construir carreteras por completo",
                         "Ampliar las carreteras no suele reducir el tráfico a largo plazo",
                         "El transporte público es más barato que construir carreteras",
                         "El tráfico ha empeorado mucho en los últimos cincuenta años"], "ans": 1,
                "skill": "global", "key": "within a few years it's just as bad as before",
                "why": "La idea central: al añadir carriles el tráfico mejora un tiempo, pero «within a few years it's just as bad as before». La opción de dejar de construir carreteras es demasiado extrema: el propio orador dice «this doesn't mean that new roads are never useful».",
            },
            {
                "q": "Según la charla, ¿por qué se produce la «demanda inducida»?",
                "opts": ["Porque la población de las ciudades crece muy deprisa",
                         "Porque, cuando conducir resulta más fácil, la gente usa más el coche",
                         "Porque las obras de las carreteras duran muchos años",
                         "Porque hay menos autobuses cuando se construyen más carriles"], "ans": 1,
                "skill": "detalle", "key": "when driving becomes easier, people drive more",
                "why": "«When driving becomes easier, people drive more»: hacen viajes que antes no hacían o eligen el coche en vez del autobús. El autobús aparece en el audio, pero no se dice que haya menos.",
            },
        ],
    },
    # ------------------------------------------------------------------ C1
    {
        "id": "c1-1", "level": "C1",
        "context": "Fragmento de una clase universitaria de historia.",
        "turns": [
            {"spk": "Profesora", "v": "bf_emma",
             "text": "Now, the standard account you'll find in most textbooks is that the printing press democratised knowledge almost overnight: that once books became cheap, literacy spread and ideas flowed freely. It's a tidy story, and it isn't entirely wrong. But it does gloss over a few inconvenient details. For one thing, for the first several decades, presses mostly churned out the same religious and legal texts that had always circulated. The novelty was in volume, not in variety. And literacy rates, where we can actually measure them, crept upward over generations rather than leaping forward. So if we want to call it a revolution, I'd suggest it was a slow-burning one. And the more interesting question, to my mind, isn't what the press made possible, but who got to decide what was printed."},
        ],
        "questions": [
            {
                "q": "¿Qué opina la profesora de la explicación habitual de los libros de texto?",
                "opts": ["Que es completamente falsa y debería abandonarse",
                         "Que no es del todo errónea, pero simplifica demasiado",
                         "Que exagera la importancia de los textos religiosos",
                         "Que es la mejor explicación de la que disponemos"], "ans": 1,
                "skill": "actitud", "key": "It's a tidy story, and it isn't entirely wrong. But it does gloss over a few inconvenient details.",
                "why": "«It's a tidy story, and it isn't entirely wrong. But it does gloss over…»: una historia demasiado ordenada, que no es falsa pero pasa por alto datos incómodos («gloss over» = pasar por encima). Es una valoración matizada, típica del registro académico de C1.",
            },
            {
                "q": "Según la profesora, ¿qué pregunta merece más atención?",
                "opts": ["Por qué la alfabetización creció tan deprisa", "Quién decidía qué se imprimía",
                         "Qué géneros nuevos aparecieron gracias a la imprenta", "Cuánto costaban los libros en los primeros años"], "ans": 1,
                "skill": "global", "key": "who got to decide what was printed",
                "why": "La estructura «the more interesting question isn't X, but Y» pone el foco en Y: «who got to decide what was printed». La opción sobre la alfabetización contradice el audio: creció despacio («crept upward»), no deprisa.",
            },
        ],
    },
    {
        "id": "c1-2", "level": "C1",
        "context": "Pódcast: entrevista a una exabogada que abrió una panadería.",
        "turns": [
            {"spk": "Presentador", "v": "am_michael",
             "text": "So you spent ten years in corporate law, and then you walked away to open a bakery. A lot of people would say that's living the dream. Was it?"},
            {"spk": "Invitada", "v": "af_heart",
             "text": "Well, I mean, the first year was anything but. I'd romanticized it, I think. I pictured myself kneading dough while the sun came up, and the reality was spreadsheets, a broken oven, and a landlord who wouldn't return my calls. There were weeks when I seriously wondered whether I'd made a terrible mistake."},
            {"spk": "Presentador", "v": "am_michael", "text": "But you stuck with it."},
            {"spk": "Invitada", "v": "af_heart",
             "text": "I did. Partly out of sheer stubbornness, if I'm honest. I'd told everyone I was doing this, and I wasn't about to go back with my tail between my legs. But somewhere in the second year, things clicked. We found our regulars, the oven got replaced, and I realized that the skills from law, negotiating, reading the small print, were actually what kept the business afloat. So no, it wasn't a dream. It was a job. Just one I happen to love."},
        ],
        "questions": [
            {
                "q": "¿Por qué no abandonó durante el primer año?",
                "opts": ["Porque el negocio ya daba beneficios",
                         "En parte por orgullo: no quería volver admitiendo un fracaso",
                         "Porque el casero le ofreció mejores condiciones",
                         "Porque sus clientes habituales la animaron a seguir"], "ans": 1,
                "skill": "implicito", "key": "I wasn't about to go back with my tail between my legs",
                "why": "«Sheer stubbornness» (pura cabezonería) y «go back with my tail between my legs» (volver con el rabo entre las piernas, es decir, humillada) indican orgullo. Los clientes habituales llegan después, en el segundo año, y el casero ni siquiera le devolvía las llamadas.",
            },
            {
                "q": "¿Cómo resume al final la experiencia?",
                "opts": ["Como el sueño que siempre había imaginado", "Como un error del que en parte se arrepiente",
                         "Como un trabajo de verdad, con sus dificultades, que le encanta",
                         "Como una etapa temporal antes de volver al derecho"], "ans": 2,
                "skill": "actitud", "key": "it wasn't a dream. It was a job. Just one I happen to love.",
                "why": "«It wasn't a dream. It was a job. Just one I happen to love»: corrige la idea romántica del presentador sin renegar de su decisión. Hay que integrar todo el discurso: dificultades reales y, a la vez, satisfacción.",
            },
        ],
    },
    {
        "id": "c1-3", "level": "C1",
        "context": "Final de una reunión de trabajo entre una jefa y un empleado.",
        "turns": [
            {"spk": "Jefa", "v": "bf_isabella",
             "text": "Right, before we wrap up: the Henderson proposal. I've had a look, and there's some really strong thinking in there. I'm just wondering whether the client will have the patience to get to it. The executive summary is, what, six pages?"},
            {"spk": "Empleado", "v": "bm_lewis", "text": "Seven, actually. I wanted to make sure all the context was there."},
            {"spk": "Jefa", "v": "bf_isabella",
             "text": "Mm. Context is good. I suppose my worry is that people at their level tend to read the first page and make up their minds. If the headline figures were up front, the rest could do the persuading. Anyway, have a think. I'm not saying tear it up. Just try to see it through their eyes. Could I have a revised version by Thursday?"},
            {"spk": "Empleado", "v": "bm_lewis", "text": "Sure. Thursday's fine."},
        ],
        "questions": [
            {
                "q": "¿Qué le está pidiendo realmente la jefa?",
                "opts": ["Que rehaga la propuesta desde cero porque no es buena",
                         "Que acorte el resumen y ponga lo más importante al principio",
                         "Que añada todavía más contexto al resumen",
                         "Que retrase la entrega porque el cliente no tiene prisa"], "ans": 1,
                "skill": "implicito", "key": "If the headline figures were up front, the rest could do the persuading",
                "why": "Nunca dice «acórtalo», pero lo da a entender: duda de que el cliente tenga paciencia para siete páginas, dice que a ese nivel se lee la primera página y se decide, y sugiere poner las cifras clave «up front» (al principio). «I'm not saying tear it up» descarta rehacerlo desde cero.",
            },
            {
                "q": "¿Cómo transmite la jefa su crítica?",
                "opts": ["De forma directa y bastante dura",
                         "De forma indirecta y diplomática, suavizando el mensaje",
                         "Con ironía, burlándose del trabajo del empleado",
                         "No hace ninguna crítica: solo pide una versión para el jueves"], "ans": 1,
                "skill": "actitud", "key": "I'm just wondering whether",
                "why": "Empieza con un elogio («some really strong thinking»), usa atenuadores («I'm just wondering», «I suppose my worry is», «Just try to…») y formula la crítica como sugerencia. Reconocer este registro diplomático es una destreza de nivel C1.",
            },
        ],
    },
    # ------------------------------------------------------------------ C2
    {
        "id": "c2-1", "level": "C2",
        "context": "Dos amigos comentan una reunión familiar.",
        "turns": [
            {"spk": "Mujer", "v": "bf_emma", "text": "So how did the big family reunion go? Did your uncle behave himself?"},
            {"spk": "Hombre", "v": "bm_george",
             "text": "Oh, flawlessly. He only brought up politics twice before the starters, and after that he kept it to one argument per course. Honestly, by his standards, it was a diplomatic triumph."},
            {"spk": "Mujer", "v": "bf_emma", "text": "And your cousin's new boyfriend? The one who does crypto?"},
            {"spk": "Hombre", "v": "bm_george",
             "text": "Spent forty minutes explaining to my grandmother why she should move her pension into something called a meme coin. She nodded the whole way through, then asked him if he'd like some more potatoes. I've never been prouder of anyone."},
            {"spk": "Mujer", "v": "bf_emma", "text": "Sounds like the potatoes did the heavy lifting."},
            {"spk": "Hombre", "v": "bm_george", "text": "Don't they always."},
        ],
        "questions": [
            {
                "q": "¿Cómo se comportó realmente el tío?",
                "opts": ["De forma impecable: no habló de política en toda la comida",
                         "Fue bastante polémico, aunque menos de lo que suele ser",
                         "Tan mal que tuvieron que pedirle que se marchara",
                         "Bien con todos, salvo con el novio de la prima"], "ans": 1,
                "skill": "implicito", "key": "by his standards, it was a diplomatic triumph",
                "why": "«Oh, flawlessly» es ironía: sacó la política dos veces antes del primer plato y tuvo «una discusión por plato». «By his standards, it was a diplomatic triumph» = para lo que es él, fue un éxito diplomático. Se portó mal, pero mejor que de costumbre.",
            },
            {
                "q": "¿Por qué dice que nunca ha estado tan orgulloso de su abuela?",
                "opts": ["Porque decidió invertir su pensión con inteligencia",
                         "Porque esquivó la conversación con elegancia, sin entrar al trapo",
                         "Porque había cocinado ella sola toda la comida",
                         "Porque entendió perfectamente cómo funcionan las criptomonedas"], "ans": 1,
                "skill": "implicito", "key": "then asked him if he'd like some more potatoes",
                "why": "La abuela escuchó cuarenta minutos asintiendo y luego le ofreció más patatas: una forma educada de ignorar la propuesta por completo. «The potatoes did the heavy lifting» (las patatas hicieron el trabajo duro) remata la broma: fueron las patatas las que zanjaron la conversación.",
            },
        ],
    },
    {
        "id": "c2-2", "level": "C2",
        "context": "Fragmento de un ensayo radiofónico sobre tecnología y nostalgia.",
        "turns": [
            {"spk": "Locutor", "v": "am_michael",
             "text": "There's a peculiar kind of nostalgia that attaches itself to technologies just as they're being superseded. We didn't romanticize the typewriter while it was the only game in town; we did it once the word processor had made it quaint. And I'd argue we're now doing the same with the paper map, praising its serendipity, its tactile charm, the way it supposedly made us more attentive to our surroundings. Some of that is true. But a good deal of it is, frankly, retrospective flattery. Most people who used paper maps used them badly, got lost regularly, and would not have described the experience as enriching at the time. None of which is to say that the navigation app on your phone is an unalloyed good. It plainly isn't. But if we're going to criticize it, we should do so on its own terms, not by comparing it with a past that never quite existed."},
        ],
        "questions": [
            {
                "q": "¿Cuál es la tesis central del locutor?",
                "opts": ["Los mapas de papel nos hacían más atentos y deberíamos recuperarlos",
                         "Las aplicaciones de navegación son claramente mejores y no merecen críticas",
                         "Idealizamos las tecnologías cuando están desapareciendo, y eso distorsiona cómo juzgamos las nuevas",
                         "La nostalgia por la máquina de escribir fue un fenómeno exagerado"], "ans": 2,
                "skill": "global", "key": "a peculiar kind of nostalgia that attaches itself to technologies just as they're being superseded",
                "why": "La tesis aparece al principio y se cierra al final: sentimos nostalgia por las tecnologías justo cuando se quedan obsoletas («superseded»), y criticamos lo nuevo comparándolo con «a past that never quite existed». La máquina de escribir y el mapa son solo ejemplos.",
            },
            {
                "q": "¿Qué actitud tiene hacia las aplicaciones de navegación?",
                "opts": ["Las defiende sin ninguna reserva",
                         "Reconoce que tienen defectos, pero pide criticarlas con argumentos justos",
                         "Cree que han destruido nuestra capacidad de orientarnos",
                         "No opina sobre ellas: solo habla de los mapas de papel"], "ans": 1,
                "skill": "actitud", "key": "None of which is to say that the navigation app on your phone is an unalloyed good. It plainly isn't.",
                "why": "«None of which is to say that… is an unalloyed good. It plainly isn't» = eso no significa que sean algo totalmente bueno; claramente no lo son. Pero pide criticarlas «on its own terms» (por lo que realmente son). Una concesión seguida de una matización: estructura argumentativa típica de C2.",
            },
        ],
    },
    {
        "id": "c2-3", "level": "C2",
        "context": "Entrevista a un investigador sobre cómo se informó de su estudio.",
        "turns": [
            {"spk": "Presentadora", "v": "af_bella",
             "text": "Your study was widely reported as proving that coffee makes you live longer. Was that a fair summary?"},
            {"spk": "Investigador", "v": "bm_fable",
             "text": "Well, it was a summary. Whether it was fair is another matter. What we actually found was an association: people who drank a moderate amount of coffee had slightly lower mortality over the period we looked at. Now, that's interesting, but coffee drinkers differ from non-drinkers in all sorts of ways we can't fully account for. So the headline, coffee is the secret to a long life, rather put the cart before the horse. I'm not complaining, exactly. It got people reading about the work. But I did get rather a lot of emails asking whether eight cups a day would be even better."},
            {"spk": "Presentadora", "v": "af_bella", "text": "And would it?"},
            {"spk": "Investigador", "v": "bm_fable", "text": "I'd hesitate to recommend it to anyone who values their sleep."},
        ],
        "questions": [
            {
                "q": "¿Qué piensa el investigador de cómo se informó sobre su estudio?",
                "opts": ["Que fue un resumen fiel de sus conclusiones",
                         "Que se exageró: se presentó una asociación como si fuera una causa",
                         "Que los periodistas ignoraron sus datos a propósito",
                         "Que dañó gravemente su reputación profesional"], "ans": 1,
                "skill": "implicito", "key": "it was a summary. Whether it was fair is another matter.",
                "why": "«It was a summary. Whether it was fair is another matter» es una crítica velada. Su estudio encontró una asociación, no una causa, y el titular «put the cart before the horse» (empezó la casa por el tejado): dio por demostrado lo que no lo estaba.",
            },
            {
                "q": "¿Qué actitud tiene ante toda esa cobertura mediática?",
                "opts": ["Está indignado y piensa pedir una rectificación",
                         "Sentimientos encontrados: le molesta la exageración, pero reconoce que dio visibilidad a su trabajo",
                         "Está encantado, porque los titulares resumían bien sus resultados",
                         "Le es indiferente, porque nadie leyó realmente el estudio"], "ans": 1,
                "skill": "actitud", "key": "I'm not complaining, exactly. It got people reading about the work.",
                "why": "«I'm not complaining, exactly. It got people reading about the work»: matiza su crítica y reconoce un efecto positivo. El cierre («I'd hesitate to recommend it to anyone who values their sleep») es un consejo irónico, no una queja airada.",
            },
        ],
    },
]


def check():
    """Validaciones del banco: niveles, claves literales, índices y número de ítems."""
    import re
    ids = set()
    per_level = {l: 0 for l in LEVELS}
    for c in CLIPS:
        assert c["id"] not in ids, c["id"]
        ids.add(c["id"])
        assert c["level"] in LEVELS
        for q in c["questions"]:
            per_level[c["level"]] += 1
            assert 0 <= q["ans"] < len(q["opts"]) == 4, (c["id"], q["q"])
            assert q["skill"] in ("detalle", "global", "actitud", "implicito"), q["skill"]
            assert any(q["key"] in t["text"] for t in c["turns"]), (c["id"], q["key"])
    assert all(n == 6 for n in per_level.values()), per_level
    return per_level


if __name__ == "__main__":
    print(check())
