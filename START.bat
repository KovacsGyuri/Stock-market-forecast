@echo off
setlocal DisableDelayedExpansion
chcp 65001 >nul

pushd "%~dp0" || (
    echo Hiba: A projekt könyvtára nem érhető el.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Hiba: A .venv virtuális Python-környezet hiányzik vagy hiányos.
    echo Készítsd elő a környezetet a README.md első indítási lépései szerint.
    goto :hiba
)

".venv\Scripts\python.exe" -B -u -X utf8 "start_app.py"
if errorlevel 1 goto :hiba
popd
exit /b 0

:hiba
echo.
echo Az indítás sikertelen. A fenti üzenet alapján javítsd a hibát, majd próbáld újra.
pause
popd
exit /b 1
