@echo off
echo Generating Code & Scale branded documents...
python business\scripts\generate-docx.py
python business\scripts\generate-pdf.py
echo.
echo Open folders:
echo   business\docx\
echo   business\pdf\
pause
