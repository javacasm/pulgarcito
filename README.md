# 🍞 Pulgarcito paso a paso

Framework reutilizable de tutoriales paso a paso: el reproductor es
siempre el mismo (`index.html`) y lo que cambia es el fichero de
datos de cada tutorial. Las migas que marcan el camino: una pantalla
por paso, lo que hay que copiar y pegar a mano, botón de siguiente
al terminar y botón de ayuda ante errores, donde pegar el código de
error o una captura para preguntar a una IA local.

**En vivo:** https://javacasm.github.io/pulgarcito/

## Tutoriales

- [Tutorial exprés: tu primer asistente local en 15 minutos](https://javacasm.github.io/pulgarcito/?t=expres)
  (`tutorial-expres.json`), del curso
  [«Crea tu agente local»](https://javacasm.github.io/curso-ia-local/).
- [Lentejas estofadas](https://javacasm.github.io/pulgarcito/?t=lentejas)
  (`tutorial-lentejas.json`): la misma idea aplicada a una receta,
  con temporizadores y «qué deberías ver/oler».
- [🔔 Telefonillo IA](https://javacasm.github.io/pulgarcito/?t=telefonillo)
  (`tutorial-telefonillo.json`): porterillo con reconocimiento facial
  con micro:bit, Huskylens y Maqueen en MakeCode, reescrito desde el
  post de El Cacharreo del 24/06/2025.
- [📱 Cerebrito de bolsillo](https://javacasm.github.io/pulgarcito/?t=cerebrito)
  (`tutorial-cerebrito.json`): una IA diminuta viviendo en tu móvil
  o tableta, Android, iPhone e iPad. Mediciones reales en
  [`resultados-cerebrito.md`](resultados-cerebrito.md).

## Qué sabe hacer el reproductor

- Una pantalla por paso, con animación, progreso y desplegable
  «Ir a» para atajar a cualquier paso.
- Variantes por sistema o equipo, comandos y enlaces con botón de
  copiar, botones grandes de enlace (tiendas de aplicaciones…).
- Párrafos, listas con viñetas, apartados titulados e imágenes,
  para que ningún paso sea un muro de texto.
- Materiales previos, cantidades, temporizadores con aviso sonoro
  y vibración, y «qué deberías ver/oler/oír».
- Panel «Algo ha fallado»: errores típicos con rescate inmediato y
  consulta preparada con el contexto del paso para tu IA local
  (Ollama configurable) o para copiar y pegar donde quieras.
- Tema claro/oscuro, botones A−/A+ que escalan todo y créditos en
  ventana emergente. Sin cuentas, sin rastreo, sin dependencias:
  un solo HTML.

## Añadir un tutorial

Un tutorial nuevo es solo un JSON nuevo. El formato de datos está
documentado en [`FORMATO.md`](FORMATO.md). Resumen: `titulo`,
`subtitulo`, `intro`, `materiales`, `creditos`, `final` y `pasos`,
cada paso con `titulo` y `texto` (párrafo o lista de párrafos) y,
según necesite, `puntos`, `apartados`, `imagen`, `comando`,
`enlace`, `variantes`, `cantidades`, `temporizador_segundos`,
`ver`/`oler`/`oir` y `errores` con su rescate.

## Créditos y licencia

Idea y tutoriales de Jose Antonio Vacas ([@javacasm](https://github.com/javacasm)),
defensor del OpenSource: cada tutorial cita a los creadores de las
herramientas y modelos que usa. Pulgarcito nació dentro del curso
[«Crea tu agente local»](https://github.com/javacasm/curso-ia-local)
y se independizó el 23/12/2026.

Licencia: [CC BY-SA 4.0](LICENSE.md), como el curso.

- [🗃️ Git con Obsidian](https://javacasm.github.io/pulgarcito/?t=gitobsidian)
  (`tutorial-git-obsidian.json`): bóveda de Obsidian con historial Git y copia en GitHub,
  con el complemento Git de Vinzent03.
