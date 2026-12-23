# 📱 Cerebrito de bolsillo — resultados reales

Mediciones del tutorial «Cerebrito de bolsillo» en equipos reales.
Se anota lo que salió, también cuando el cerebrito se equivoca: eso
también es el experimento.

## 2026-12-23 · Redmi Note 13 4G · Qwen3 1.7B oficial Q8_0

- Equipo: Redmi Note 13 4G (Snapdragon 685, 8 GB de RAM física).
- Aplicación: PocketPal AI.
- Modelo: `Qwen/Qwen3-1.7B-GGUF`, fichero `Qwen3-1.7B-Q8_0.gguf`
  (1,83 GB), con `/no_think`.
- Primera pregunta del tutorial (explicar en español, en menos de
  80 palabras, qué es un modelo de lenguaje local, con una ventaja
  y un inconveniente).
- **Velocidad: 5,16 tokens/s** (194 ms/token).
- **Tiempo hasta la primera palabra (TTFT): 4.961 ms**, casi
  5 segundos.
- Batería tras la respuesta: **22 %** (estaba al 28 % al cargar el
  modelo, a las 19:25; captura del resultado a las 20:18).

### Valoración honesta

La velocidad es usable para leer sin desesperar, pero es ritmo de
cerebrito, no de asistente ágil: en el Legion, qwen3:8b —un modelo
mucho mayor— genera varias veces más rápido.

La respuesta fue breve y en español, como se pedía, pero con un
error de concepto importante: definió «modelo de lenguaje local»
como «entrenado en un idioma específico» y dio como ventaja que
«mejora la precisión en ese idioma». No es eso: «local» significa
que se ejecuta en el propio dispositivo, sin enviar los datos a la
nube. El inconveniente que dio, el consumo de recursos, sí es
correcto.

Conclusión de esta primera medición: el 1.7B en Q8_0 cabe y
responde en un móvil modesto, a unos 5 tokens/s, pero hay que
comprobar lo que dice: fluidez no es lo mismo que acierto.

## 2026-12-23 · iPad de 9ª generación · Qwen3 0.6B oficial Q8_0

- Equipo: iPad de 9ª generación (chip A13, 3 GB de RAM).
- Aplicación: PocketPal AI.
- Modelo: `Qwen/Qwen3-0.6B-GGUF`, fichero `Qwen3-0.6B-Q8_0.gguf`
  (0,64 GB), con `/no_think`.
- Misma primera pregunta del tutorial que en el Redmi.
- **Velocidad: 37,07 tokens/s** (27 ms/token).
- **Tiempo hasta la primera palabra (TTFT): 1.284 ms**.

### Valoración honesta

La respuesta también fue breve y en español, pero la definición fue
peor que la del 1.7B: «una computación que se basa en un lenguaje de
programación para generar contenido». La ventaja que dio era
tautológica —no explicaba nada— y el inconveniente, velocidad y
calidad limitadas, sí era correcto.

### El compromiso velocidad/calidad, en dos equipos

| Equipo y modelo | Velocidad | Primera palabra |
| --- | ---: | ---: |
| Redmi Note 13 4G · Qwen3 1.7B Q8_0 | 5,16 tokens/s | 4.961 ms |
| iPad 9ª gen. · Qwen3 0.6B Q8_0 | 37,07 tokens/s | 1.284 ms |

Ojo: cambian a la vez el equipo y el modelo, así que no es una
comparación pura de tamaños. Aun así, el contraste enseña el
compromiso: el pequeño en el iPad responde unas siete veces más
rápido y empieza en poco más de un segundo, pero se equivoca más;
el mediano en el Redmi va a ritmo de lectura tranquila y tampoco
acierta la definición, aunque se acerca más.

Para gente cercana, la lección práctica es elegir según el equipo y
no fiarse por la fluidez: a estos tamaños, el cerebrito sirve para
probar, resumir y jugar, comprobando siempre lo que afirma.

## 2026-12-23 (noche) · Modo avión y mini examen

### Redmi Note 13 4G · Qwen3 1.7B Q8_0

- Repetida la primera pregunta con el móvil cargando: **5,33
  tokens/s**, 4.464 ms hasta la primera palabra, misma respuesta y
  mismo error. Cargar no influye de forma apreciable; el límite es
  el Snapdragon 685 moviendo 1,83 GB de modelo.
- Sin conexión responde igual (5,08 tokens/s) y llega a la
  conclusión correcta —no necesita internet—, aunque repite el
  error de «idioma específico». Ojo al tiempo hasta la primera
  palabra: **14.194 ms**, porque arrastraba la conversación
  anterior en el contexto y tuvo que releerla. Cada turno añadido
  hace más lenta la espera inicial.
- Mini examen: el resumen condensa de verdad y la contraseña
  segura para un niño de diez años está muy bien explicada en tres
  frases. La de calcular, con `/no_think`, **falla: 15 km/h**
  (lo correcto es 90), aunque obedece el formato de solo número y
  unidad.
- Repetida la de calcular con **Think** encendido: piensa paso a
  paso (60÷40=1,5; 1,5×60=90) y **acierta: 90**, aunque se le
  olvida la unidad. Sin pensar, adivina; pensando en voz alta,
  calcula. El precio es tiempo a 5 tokens/s.

### iPad de 9ª generación · Qwen3 0.6B Q8_0

- Sin conexión responde a unos **33 tokens/s**, pero su explicación
  no dice nada: «sin conexión a internet, la respuesta se realiza
  sin conexión». Demuestra que funciona sin internet, no sabe
  explicar por qué.
- Mini examen: resumen aprobado justo (casi copia el original),
  contraseña aprobada con tropiezos («clara, lengua» por «larga»)
  y cálculo **suspendido: 60 km/h**, sin obedecer lo de responder
  solo con número y unidad.
- Con **Think** encendido tampoco: **1,5 km/h** (el 60÷40 sin
  convertir a horas) y empezó a responder en 205 ms, sin caja de
  razonamiento: en el 0.6B el modo pensar ni siquiera sale.

### Conclusión de la noche

El tamaño manda dos veces: en saber y en saber razonar. El 1.7B
pensando acierta el cálculo; el 0.6B ni pensando. Y el contexto
acumulado se paga en espera inicial, sobre todo en el móvil.

## 2026-12-23 · Tablet Lenovo de Mariluz · Qwen3 1.7B Q8_0

Primera probadora cercana: Mariluz siguió el tutorial en su tablet
y mandó las capturas a su Muse, que nos pasó los resultados.

- Equipo: Lenovo Idea Tab Pro (TB373FU), 8 GB de RAM, MediaTek
  Dimensity 8300, Android 16.
- Modelo: Qwen3-1.7B-Q8_0, el mismo del Redmi.
- **Velocidad: entre 14,16 y 15,83 tokens/s**, con la primera
  respuesta en **menos de 1,4 segundos**.
- Mini examen: las preguntas previas, correctas según su Muse. La
  de calcular (60 km en 40 minutos) primero salió mal, 30 km/h, y
  al repetirla **con el modo Think activado** acertó: **90 km/h**.
  Corrección de Jose, que estaba presente: el acierto fue por
  pensar en voz alta, igual que en su Redmi.
- No consta: modo avión, batería antes/después, calor ni
  dificultades siguiendo el tutorial.

### La tabla crece

| Equipo y modelo | Velocidad | Primera palabra |
| --- | ---: | ---: |
| Redmi Note 13 4G · Qwen3 1.7B Q8_0 | 5,16 tokens/s | 4.961 ms |
| Lenovo Idea Tab Pro · Qwen3 1.7B Q8_0 | 14,16–15,83 tokens/s | <1.400 ms |
| iPad 9ª gen. · Qwen3 0.6B Q8_0 | 37,07 tokens/s | 1.284 ms |

Aquí sí hay comparación pura de hardware: mismo modelo 1.7B en el
Redmi y en el tablet, y el Dimensity 8300 va unas **tres veces más
rápido** que el Snapdragon 685, empezando a responder en menos de
un segundo y medio frente a casi cinco. El chip manda tanto como
el tamaño del modelo.
