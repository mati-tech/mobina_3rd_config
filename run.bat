@echo off
set COMMAND=%1
if "%COMMAND%"=="" set COMMAND=test
if "%COMMAND%"=="test" goto test
if "%COMMAND%"=="assemble" goto assemble
if "%COMMAND%"=="run" goto run

echo Usage: run.bat [test^|assemble^|run] [arguments...]
exit /b 2

:test
python -m unittest discover -s tests -v
exit /b %ERRORLEVEL%

:assemble
shift
python -m src.uvm.assembler %*
exit /b %ERRORLEVEL%

:run
shift
python -m src.uvm.interpreter %*
exit /b %ERRORLEVEL%
