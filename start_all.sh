#!/bin/bash

echo "========================================"
echo "Starting Complete Project"
echo "========================================"
echo ""

echo "[1/3] Starting ML Flask API (Port 5000)..."
gnome-terminal -- bash -c "python ml_models/api.py; exec bash" 2>/dev/null || \
xterm -e "python ml_models/api.py" 2>/dev/null || \
osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'\" && python ml_models/api.py"' 2>/dev/null &
sleep 3

echo "[2/3] Starting FastAPI Backend (Port 8000)..."
gnome-terminal -- bash -c "cd backend && python main.py; exec bash" 2>/dev/null || \
xterm -e "cd backend && python main.py" 2>/dev/null || \
osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'/backend\" && python main.py"' 2>/dev/null &
sleep 3

echo "[3/3] Starting Next.js Frontend (Port 3000)..."
gnome-terminal -- bash -c "npm run dev; exec bash" 2>/dev/null || \
xterm -e "npm run dev" 2>/dev/null || \
osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'\" && npm run dev"' 2>/dev/null &
sleep 3

echo ""
echo "========================================"
echo "All services started!"
echo "========================================"
echo ""
echo "ML API:      http://localhost:5000"
echo "FastAPI:     http://127.0.0.1:8000"
echo "Frontend:    http://localhost:3000"
echo "Factory:     http://localhost:3000/factory"
echo ""
echo "Opening factory page in browser..."
sleep 2

# Open browser
if command -v xdg-open > /dev/null; then
    xdg-open http://localhost:3000/factory
elif command -v open > /dev/null; then
    open http://localhost:3000/factory
else
    echo "Please open http://localhost:3000/factory in your browser"
fi

echo ""
echo "To stop all services, close all terminal windows"
echo ""
