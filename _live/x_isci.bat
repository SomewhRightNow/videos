@echo off
chcp 65001 >nul
title X ISCISI - acik birak
cd /d "%~dp0.."
git pull -q --ff-only origin workspace
python -m pip install -q -U yt-dlp
python _live\x_isci.py
pause
