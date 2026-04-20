@echo off
echo ========================================
echo Starting Complete Project
echo ========================================
echo.

echo [1/3] Starting ML Flask API (Port 5000)...
start "ML API" cmd /k "python ml_models/api.py"
timeout /t 3 /nobreak >nul

echo [2/3] Starting FastAPI Backend (Port 8000)...
start "FastAPI" cmd /k "cd backend && python main.py"
timeout /t 3 /nobreak >nul

echo [3/3] Starting Next.js Frontend (Port 3000)...
start "Next.js" cmd /k "npm run dev"
timeout /t 3 /nobreak >nul

echo.
echo ========================================
echo All services started!
echo ========================================
echo.
echo ML API:      http://localhost:5000
echo FastAPI:     http://127.0.0.1:8000
echo Frontend:    http://localhost:3000
echo Factory:     http://localhost:3000/factory
echo.
echo Press any key to open factory page in browser...
pause >nul

start http://localhost:3000/factory

echo.
echo To stop all services, close all terminal windows
echo.
pause
