@echo off
echo Binance Futures Order Bot
echo ========================
echo.

if "%1"=="" (
    echo Usage: run_bot.bat [order_type] [arguments]
    echo Example: run_bot.bat market BTCUSDT BUY 0.01
    echo.
    echo For help: run_bot.bat --help
    echo.
    exit /b
)

py -m src.bot_controller %*