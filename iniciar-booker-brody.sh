#!/bin/bash
# Booker Brody · arranque con un solo clic (macOS)
# 1) enciende Ollama con los modelos del disco T5 EVO, 2) arranca la app, 3) abre el navegador.
cd "$(dirname "$0")" || exit 1
CARPETA="$(pwd)"
PUERTO="${PUERTO:-3000}"
MODELOS="${BB_MODELOS:-/Volumes/T5 EVO/IslandCrew/ollama_models}"
MODELO="${BB_MODELO:-qwen2.5:7b}"
OLLAMA_PID=""; NODE_PID=""

parar() {
  echo; echo "Cerrando Booker Brody…"
  [ -n "$NODE_PID" ] && kill "$NODE_PID" 2>/dev/null
  [ -n "$OLLAMA_PID" ] && kill "$OLLAMA_PID" 2>/dev/null
  exit 0
}
trap parar INT TERM HUP
salir() { echo; echo "✗ $1"; echo; read -r -p "Pulsa Enter para cerrar esta ventana…" _; exit 1; }
ollama_vivo() { curl -sf --max-time 2 "http://127.0.0.1:11434/api/tags" -o /dev/null; }

echo "=== Booker Brody ==="

# --- Node y piezas de la app
command -v node >/dev/null 2>&1 || salir "Falta Node.js. Instálalo desde https://nodejs.org (versión LTS) y vuelve a abrir."
if [ ! -d node_modules ]; then
  echo "Primera vez: instalando las piezas de la app (1-2 minutos)…"
  npm install || salir "No se pudieron instalar las piezas (npm install). Revisa tu conexión a internet."
fi
[ -f .env ] || { [ -f .env.example ] && cp .env.example .env; }

# --- La IA
if grep -qs '^PROVIDER=anthropic' .env; then
  echo "IA: en la nube (clave en .env)"
elif ollama_vivo; then
  echo "IA: Ollama ya estaba encendido ✓"
else
  [ -d "$MODELOS" ] || salir "No encuentro el disco T5 EVO (ahí está el modelo de IA). Conéctalo y vuelve a abrir."
  command -v ollama >/dev/null 2>&1 || salir "No encuentro el comando «ollama»."
  echo "Encendiendo Ollama (modelos en: $MODELOS)…"
  OLLAMA_MODELS="$MODELOS" ollama serve >/tmp/booker-brody-ollama.log 2>&1 &
  OLLAMA_PID=$!
  for _ in $(seq 1 30); do ollama_vivo && break; sleep 1; done
  ollama_vivo || salir "Ollama no arrancó. Detalles en /tmp/booker-brody-ollama.log"
  echo "IA: Ollama encendido ✓"
fi
if ! grep -qs '^PROVIDER=anthropic' .env; then
  curl -s --max-time 3 "http://127.0.0.1:11434/api/tags" | grep -q "\"$MODELO\"" \
    || echo "⚠ No veo el modelo $MODELO en Ollama. Si la IA falla, revisa que el disco T5 EVO esté conectado."
fi

# --- ¿El puerto ya está ocupado?
if lsof -nP -iTCP:"$PUERTO" -sTCP:LISTEN >/dev/null 2>&1; then
  PID_VIEJO=$(lsof -nP -t -iTCP:"$PUERTO" -sTCP:LISTEN | head -1)
  DIR_VIEJO=$(lsof -a -p "$PID_VIEJO" -d cwd -Fn 2>/dev/null | sed -n 's/^n//p')
  if [ "$DIR_VIEJO" = "$CARPETA" ]; then
    echo "La app ya estaba abierta. Abriendo el navegador…"; open "http://localhost:$PUERTO"; exit 0
  fi
  echo "El puerto $PUERTO lo usa otra copia de la app (carpeta: ${DIR_VIEJO:-desconocida})."
  read -r -p "¿Cerrarla y abrir esta? (s/n) " R
  [ "$R" = "s" ] || [ "$R" = "S" ] || exit 0
  kill "$PID_VIEJO" 2>/dev/null; sleep 1
fi

# --- La app
PORT="$PUERTO" node server.js &
NODE_PID=$!
for _ in $(seq 1 20); do curl -sf --max-time 1 "http://127.0.0.1:$PUERTO/" -o /dev/null && break; sleep 1; done
curl -sf --max-time 2 "http://127.0.0.1:$PUERTO/" -o /dev/null || salir "La app no arrancó. Mira el mensaje de arriba."
open "http://localhost:$PUERTO"
echo
echo "✓ Booker Brody está abierto en http://localhost:$PUERTO"
echo "  Para apagarlo: pulsa Ctrl+C o cierra esta ventana."
wait "$NODE_PID"
parar
