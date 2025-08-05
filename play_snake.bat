@echo off
REM Terminal Snake Game Launcher
REM This batch file makes it easy to run the Snake game

echo ========================================
echo       TERMINAL SNAKE GAME
echo ========================================
echo.
echo Game Controls:
echo - Use Arrow Keys to move the snake
echo - Press Q to quit the game
echo - Press R to restart when game over
echo.
echo Make sure your terminal window is at least 40x20 for best experience!
echo.
echo Press any key to start the game...
pause >nul

C:\Users\chhim\AppData\Local\Programs\Python\Python312\python.exe "D:\02_Development\Python\SnakeGame\snake_game.py"

echo.
echo ========================================
echo Thanks for playing Terminal Snake!
echo ========================================
pause
