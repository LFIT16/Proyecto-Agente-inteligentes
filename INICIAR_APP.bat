@echo off
cd /d "%~dp0"
echo Iniciando ConciliaQR Web UI en http://127.0.0.1:8000 ...
start "" http://127.0.0.1:8000
..\Curso-Agentes-AI-Estudiantes\.venv\Scripts\python.exe src\app_web.py
pause
