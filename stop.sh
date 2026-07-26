#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────
#  Open-Viability — Stop Script
#  Gracefully terminates processes running on port 8080
#  (FastAPI backend) and port 3005 (Next.js frontend).
#
#  Usage:
#    ./stop.sh
# ─────────────────────────────────────────────────────────────

set -euo pipefail

BACKEND_PORT=8080
FRONTEND_PORT=3005

# ── Colour helpers (only in interactive TTY) ─────────────────
if [ -t 1 ]; then
  BOLD='\033[1m'
  CYAN='\033[0;36m'
  GREEN='\033[0;32m'
  YELLOW='\033[0;33m'
  RED='\033[0;31m'
  RESET='\033[0m'
else
  BOLD=''; CYAN=''; GREEN=''; YELLOW=''; RED=''; RESET=''
fi

echo -e "${BOLD}${CYAN}"
echo "╔══════════════════════════════════════════╗"
echo "║      Open-Viability — Service Stop       ║"
echo "╚══════════════════════════════════════════╝${RESET}"
echo ""

# ── Stop a service on a given port ───────────────────────────
stop_port() {
  local name="$1"
  local port="$2"
  local pids

  pids=$(lsof -ti :"$port" 2>/dev/null || true)

  if [[ -z "$pids" ]]; then
    echo -e "${CYAN}ℹ️   $name (port $port) — not running.${RESET}"
    return
  fi

  echo -e "${YELLOW}🛑  Stopping $name on port $port (PID: $(echo "$pids" | tr '\n' ' '))...${RESET}"

  # Graceful SIGTERM first
  echo "$pids" | xargs kill -15 2>/dev/null || true
  sleep 1

  # Force SIGKILL if still alive
  pids=$(lsof -ti :"$port" 2>/dev/null || true)
  if [[ -n "$pids" ]]; then
    echo -e "${RED}⚠️   Force killing (PID: $(echo "$pids" | tr '\n' ' '))...${RESET}"
    echo "$pids" | xargs kill -9 2>/dev/null || true
    sleep 0.5
  fi

  echo -e "${GREEN}✅  $name stopped.${RESET}"
}

stop_port "Backend  (FastAPI / Uvicorn)" $BACKEND_PORT
stop_port "Frontend (Next.js)" $FRONTEND_PORT

echo ""
echo -e "${BOLD}${GREEN}✅  All Open-Viability services are stopped.${RESET}"
echo ""
