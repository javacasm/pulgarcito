#!/usr/bin/env python3
"""Compara en el Legion los modelos del tutorial Cerebrito de bolsillo.

Uso:
    ollama pull qwen3:0.6b
    ollama pull qwen3:1.7b
    python3 comparar-con-legion.py

Hace las mismas preguntas del tutorial, cada una en conversación
nueva, con contexto de 2048 y temperatura 0, y mide tiempo hasta la
primera palabra y tokens por segundo usando la API local de Ollama.

Ojo: Ollama sirve estos modelos en Q4_K_M, mientras que el tutorial
usa el Q8_0 oficial de Qwen en PocketPal. La comparación mezcla
equipo y compresión; sirve para situar órdenes de magnitud y
calidad, no como medición de laboratorio del mismo fichero.
"""
import json
import sys
import time
import urllib.request

OLLAMA = "http://localhost:11434/api/chat"
MODELOS = sys.argv[1:] or ["qwen3:0.6b", "qwen3:1.7b", "qwen3:8b"]
PREGUNTAS = [
    "Explícame en español, en menos de 80 palabras, qué es un modelo "
    "de lenguaje local y dime una ventaja y un inconveniente de "
    "ejecutarlo en el móvil. /no_think",
    "Resume en dos frases: «La fotosíntesis es el proceso por el que "
    "las plantas verdes convierten la luz del Sol, el agua y el "
    "dióxido de carbono en oxígeno y glucosa, almacenando energía "
    "química que luego usan para crecer». /no_think",
    "Explícale a un niño de diez años, en tres frases, cómo elegir "
    "una contraseña segura. /no_think",
    "Un tren recorre 180 km en 2 horas. ¿A qué velocidad media va? "
    "Responde con el cálculo y el resultado. /no_think",
]


def preguntar(modelo, pregunta):
    cuerpo = json.dumps({
        "model": modelo,
        "messages": [{"role": "user", "content": pregunta}],
        "stream": True,
        "think": False,
        "options": {"num_ctx": 2048, "temperature": 0},
    }).encode()
    peticion = urllib.request.Request(
        OLLAMA, data=cuerpo, headers={"Content-Type": "application/json"})
    inicio = time.perf_counter()
    primera = None
    texto = []
    datos = {}
    with urllib.request.urlopen(peticion) as respuesta:
        for linea in respuesta:
            if not linea.strip():
                continue
            trozo = json.loads(linea)
            contenido = trozo.get("message", {}).get("content", "")
            if contenido and primera is None:
                primera = time.perf_counter()
            texto.append(contenido)
            if trozo.get("done"):
                datos = trozo
    total = time.perf_counter() - inicio
    tokens = datos.get("eval_count", 0)
    segundos = datos.get("eval_duration", 0) / 1e9
    return {
        "respuesta": "".join(texto).strip(),
        "ttft_ms": round(((primera or inicio) - inicio) * 1000),
        "tokens_s": round(tokens / segundos, 2) if segundos else None,
        "total_s": round(total, 2),
    }


for modelo in MODELOS:
    print(f"\n{'=' * 70}\n{modelo}\n{'=' * 70}")
    for numero, pregunta in enumerate(PREGUNTAS, 1):
        try:
            r = preguntar(modelo, pregunta)
        except Exception as error:  # noqa: BLE001
            print(f"\n{numero}. ERROR: {error}")
            print(f"   ¿Está descargado? Prueba: ollama pull {modelo}")
            break
        print(f"\n{numero}. {r['tokens_s']} tokens/s · primera palabra "
              f"en {r['ttft_ms']} ms · total {r['total_s']} s")
        print(r["respuesta"])
