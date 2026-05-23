# Token Probability Explorer

Demo didáctica para visualizar el efecto de la **temperatura** en modelos de lenguaje (LLMs — Large Language Models). Diseñada para clases online.

## ¿Qué hace?

Muestra la distribución de probabilidad del siguiente token para la frase:

> *"No por mucho madrugar amanece más ___"*

Al mover el slider de temperatura, las barras se actualizan en tiempo real y el token ganador aparece incrustado en la frase.

```
T = 0.1  →  " temprano" ████████████████░░░  92%   ← determinista
             " pronto"  ██░░░░░░░░░░░░░░░░░░   5%

T = 2.0  →  " temprano" ████░░░░░░░░░░░░░░░░  38%   ← caótico
             " pronto"  ███░░░░░░░░░░░░░░░░░  31%
             " tarde"   ██░░░░░░░░░░░░░░░░░░  18%
             ...
```

## Stack

| Capa | Tecnología |
|---|---|
| Frontend | HTML + Vanilla JS (sin frameworks) |
| Backend | FastAPI + Python 3.11 |
| Modelo | `gpt-3.5-turbo-instruct` vía OpenAI `/v1/completions` |
| Logprobs | Top-5 tokens con probabilidades reales |

## Requisitos

- Python 3.11+
- [uv](https://github.com/astral-sh/uv)
- API key de OpenAI

## Instalación

```bash
# 1. Clonar e instalar dependencias
uv sync

# 2. Configurar credenciales
cp .env.example .env
# Editar .env y agregar: OPENAI_API_KEY=sk-...

# 3. Lanzar
uv run uvicorn server:app --reload --port 8001

# (Opcional) Liberar el puerto 8001 si ya está ocupado
kill $(lsof -ti :8001)
```

Abrir **http://localhost:8001**

## Uso en clase

1. Lanzar el servidor localmente
2. Compartir pantalla en la videollamada
3. Mover el slider de temperatura mientras narras:
   - **T → 0**: el modelo es casi determinista, "temprano" domina
   - **T = 1**: distribución estándar de entrenamiento
   - **T → 2**: distribución aplanada, tokens improbables emergen

El token ganador aparece directamente en la frase y cambia con cada consulta.

## Estructura

```
.
├── index.html        # UI (frase, slider, barras de probabilidad)
├── server.py         # Proxy FastAPI → OpenAI completions API
├── .env.example      # Template de configuración (nunca commitear .env)
└── openspec/         # Historial de cambios y especificaciones
```

## Notas pedagógicas

- Se usa el endpoint **legacy `/v1/completions`** (no chat) para que el modelo prediga la continuación del texto, no una respuesta asistente
- La probabilidad se calcula como `exp(logprob)` — matemática determinista en el servidor, no en el LLM
- Top-5 tokens (límite del endpoint instruct)
