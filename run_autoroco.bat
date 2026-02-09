@echo off
setlocal enabledelayedexpansion

:: ============================================
:: autoroco 自动运行脚本
:: 版本: 1.0
:: ============================================

echo.
echo ============================================
echo        autoroco 自动运行程序
echo ============================================
echo.

:: 设置工作目录为脚本所在目录
cd /d "%~dp0"
echo [信息] 工作目录: %cd%
echo.

:: 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请安装Python 3.7或更高版本
    echo [提示] 可以从 https://www.python.org/downloads/ 下载
    pause
    exit /b 1
)

:: 显示Python版本
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set "python_version=%%i"
echo [信息] Python版本: !python_version!
echo.

:: 检查必要模块
echo [信息] 检查必要Python模块...

python -c "import pyautogui" 2>nul
if errorlevel 1 (
    echo [错误] 缺少模块: pyautogui
    echo [提示] 运行: pip install pyautogui
    set /p install_pyautogui="是否立即安装? (Y/N): "
    if /i "!install_pyautogui!"=="Y" (
        echo [信息] 正在安装pyautogui...
        pip install pyautogui
    ) else (
        echo [错误] 缺少必要模块，程序无法运行
        pause
        exit /b 1
    )
    echo.
)

python -c "import cv2" 2>nul
if errorlevel 1 (
    echo [错误] 缺少模块: opencv-python
    echo [提示] 运行: pip install opencv-python
    set /p install_cv2="是否立即安装? (Y/N): "
    if /i "!install_cv2!"=="Y" (
        echo [信息] 正在安装opencv-python...
        pip install opencv-python
    ) else (
        echo [错误] 缺少必要模块，程序无法运行
        pause
        exit /b 1
    )
    echo.
)

:: 运行主程序
echo ============================================
echo [信息] 启动autoroco主程序...
echo ============================================
echo.

:: 运行Python程序
python autoroco.py

:: 检查退出代码
if errorlevel 1 (
    echo.
    echo [警告] 程序异常退出 (错误码: %errorlevel%)
    pause
    exit /b 1
) else (
    echo.
    echo [信息] 程序正常结束
)

echo.
echo ============================================
echo        autoroco 运行完成
echo ============================================
echo.

pause
endlocal