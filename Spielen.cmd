@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Krimifaelle - Server
set "PY=py -3"
%PY% -c "import qrcode" >nul 2>nul || set "PY=python"
cls
echo.
echo   ==================================================
echo    KRIMIFAELLE  -  lokaler Server fuer Handy und PC
echo   ==================================================
echo.
%PY% -c "import socket;s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.connect(('8.8.8.8',80));print('    Handy:   http://' + s.getsockname()[0] + ':8099/')"
echo    Rechner: http://127.0.0.1:8099/
echo.
echo    Das Handy muss im gleichen WLAN sein.
echo    Fenster offen lassen. Beenden mit Strg+C.
echo.
start "" http://127.0.0.1:8099/
%PY% server.py
echo.
echo Server beendet.
pause
