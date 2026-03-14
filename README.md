# Strands Agents Project

Proyecto base para construir agentes con Strands Agents.

## Instalación

1. Crea un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

3. Configura las variables de entorno:
```bash
cp .env.example .env
# Edita .env con tus API keys
```

## Uso

Ejecuta el agente:
```bash
python agent.py
```

## Estructura

- `agent.py` - Archivo principal del agente
- `requirements.txt` - Dependencias del proyecto
- `.env.example` - Plantilla de variables de entorno
- `.env` - Variables de entorno (no incluido en git)
