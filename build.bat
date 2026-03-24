@echo off
echo ================================================
echo   Building Word to PDF Converter .exe
echo ================================================
echo.

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Building executable with PyInstaller...
pyinstaller --onefile --windowed --name "WordToPDF" --add-binary "C:\Windows\System32\msvcr120.dll;." --add-binary "C:\Windows\System32\msvcp120.dll;." word_to_pdf_converter.py

echo.
echo ================================================
echo   Build Complete!
echo   Executable location: dist\WordToPDF.exe
echo ================================================
pause
