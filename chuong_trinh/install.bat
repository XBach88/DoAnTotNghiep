@echo off
echo ======================================
echo   ChainageTag - Cai dat thu vien
echo ======================================
echo.
echo Dang cai: easyocr, customtkinter, pillow...
python -m pip install -r "%~dp0requirements.txt"
if errorlevel 1 (
    echo Cai dat that bai. Kiem tra Python va ket noi mang.
    pause
    exit /b 1
)
echo.
echo ======================================
echo   Cai dat xong! Chay bang lenh:
echo   Mo run.bat trong thu muc chuong_trinh
echo ======================================
pause
