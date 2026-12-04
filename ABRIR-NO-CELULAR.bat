@echo off
chcp 65001 >nul
title Diretor de Reels - Brakkar Motors
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Nao achei o Python no PATH.
  echo Instale em python.org marcando "Add python.exe to PATH".
  pause
  exit /b 1
)
python servir.py
pause
