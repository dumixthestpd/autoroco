@echo off
setlocal enabledelayedexpansion

:: ============================================
:: autoroco 环境安装脚本
:: ============================================

echo.
echo ============================================
echo        autoroco 环境安装脚本
echo ============================================
echo.

:: 设置工作目录为脚本所在目录
cd /d "%~dp0"
echo [信息] 安装目录: %cd%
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

:: 安装必要模块
echo [信息] 安装必要Python模块...

echo 1. 安装 pyautogui...
pip install pyautogui
echo.

echo 2. 安装 opencv-python...
pip install opencv-python
echo.

:: 验证安装
echo [信息] 验证模块安装...
python -c "import pyautogui; print('? pyautogui 安装成功')"
python -c "import cv2; print('? opencv-python 安装成功')"
echo.

echo ============================================
echo        安装完成！
echo.
echo [提示] 首次运行时会创建配置文件
echo        请按照提示输入必要的配置信息
echo.
echo [运行] 运行 run_autoroco.bat 启动程序
echo ============================================
echo.

pause
endlocal