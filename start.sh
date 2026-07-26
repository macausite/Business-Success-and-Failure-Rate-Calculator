#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────
#  Open-Viability — Start Script
#  Launches the FastAPI backend (port 8080) and
#  Next.js frontend (port 3005) in parallel.
#  Press Ctrl+C to stop both services.
# ─────────────────────────────────────────────────────────────

set -euo pipefail

# ── Colour helpers ────────────────────────────────────────────
BOLD='\033[1m'
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
RESET='\033[0m'

BACKEND_PORT=8080
FRONTEND_PORT=3005

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$SCRIPT_DIR/backend"
FRONTEND_DIR="$SCRIPT_DIR/frontend"

# ── Utility: free a port ──────────────────────────────────────
free_port() {
  local port=$1
  local pids
  pids=$(lsof -ti :"$port" 2>/dev/null || true)
  if [[ -n "$pids" ]]; then
    echo -e "${YELLOW}⚠  Killing existing process on port $port (PID: $pids)${RESET}"
    echo "$pids" | xargs kill -9 2>/dev/null || true
    sleep 0.5
  fi
}

# ── Trap: stop both services on Ctrl+C ───────────────────────
cleanup() {
  echo -e "\n${YELLOW}🛑  Stopping services...${RESET}"
  [[ -n "${BACKEND_PID:-}" ]]  && kill "$BACKEND_PID"  2>/dev/null || true
  [[ -n "${FRONTEND_PID:-}" ]] && kill "$FRONTEND_PID" 2>/dev/null || true
  echo -e "${GREEN}✅  All services stopped. Goodbye!${RESET}"
  exit 0
}
trap cleanup SIGINT SIGTERM

# ── Preflight checks ─────────────────────────────────────────
echo -e "${BOLD}${CYAN}"
echo "╔══════════════════════════════════════════╗"
echo "║      Open-Viability — Service Start      ║"
echo "╚══════════════════════════════════════════╝${RESET}"

# Check Python
if ! command -v python3 &>/dev/null; then
  echo -e "${RED}✗  python3 not found. Please install Python 3.9+.${RESET}"
  exit 1
fi

# Check Node / npm
if ! command -v npm &>/dev/null; then
  echo -e "${RED}✗  npm not found. Please install Node.js 18+.${RESET}"
  exit 1
fi

# Check backend directory
if [[ ! -f "$BACKEND_DIR/app/main.py" ]]; then
  echo -e "${RED}✗  Backend not found at $BACKEND_DIR${RESET}"
  exit 1
fi

# Check frontend directory
if [[ ! -f "$FRONTEND_DIR/package.json" ]]; then
  echo -e "${RED}✗  Frontend not found at $FRONTEND_DIR${RESET}"
  exit 1
fi

# ── Free ports ───────────────────────────────────────────────
free_port $BACKEND_PORT
free_port $FRONTEND_PORT

# ── Start Backend ─────────────────────────────────────────────
echo -e "\n${CYAN}🚀  Starting Backend  →  http://localhost:${BACKEND_PORT}${RESET}"
(
  cd "$BACKEND_DIR"
  python3 -m uvicorn app.main:app \
    --host 0.0.0.0 \
    --port "$BACKEND_PORT" \
    --reload \
    2>&1 | sed "s/^/$(printf '\033[0;36m')[Backend]$(printf '\033[0m') /"
) &
BACKEND_PID=$!

# ── Wait for backend to be ready ─────────────────────────────
echo -e "${YELLOW}⏳  Waiting for backend to be ready...${RESET}"
for i in $(seq 1 20); do
  if curl -s "http://localhost:${BACKEND_PORT}/api/v1/health" &>/dev/null || \
     curl -s "http://localhost:${BACKEND_PORT}/docs" &>/dev/null; then
    echo -e "${GREEN}✅  Backend is up!${RESET}"
    break
  fi
  sleep 1
done

# ── Start Frontend ───────────────────────────────────────────
echo -e "\n${GREEN}🚀  Starting Frontend →  http://localhost:${FRONTEND_PORT}${RESET}"
(
  cd "$FRONTEND_DIR"
  npm run dev -- --port "$FRONTEND_PORT" \
    2>&1 | sed "s/^/$(printf '\033[0;32m')[Frontend]$(printf '\033[0m') /"
) &
FRONTEND_PID=$!

# ── Summary ──────────────────────────────────────────────────
echo -e "\n${BOLD}${GREEN}"
echo "╔══════════════════════════════════════════════════════════╗"
echo "║  ✅  Both services are starting up!                      ║"
printf "║  🔹  Backend  →  http://localhost:%-3s (FastAPI + Uvicorn) ║\n" "$BACKEND_PORT"
printf "║  🔹  Frontend →  http://localhost:%-4s (Next.js)           ║\n" "$FRONTEND_PORT"
echo "║                                                          ║"
echo "║  API Docs →  http://localhost:8080/docs                  ║"
echo "║                                                          ║"
echo "║  Press Ctrl+C to stop both services                      ║"
echo "╚══════════════════════════════════════════════════════════╝${RESET}"

# ── Keep alive ───────────────────────────────────────────────
wait
