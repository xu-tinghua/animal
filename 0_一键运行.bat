@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================
echo 校园流浪动物救助领养系统 - 一键运行
echo ========================================
echo.

for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8001" ^| findstr "LISTENING"') do (
    echo 8001 端口已经被进程 %%a 占用，可能是旧项目还在运行。
    echo 请先关闭旧的命令行窗口，或双击 00_关闭旧服务.bat。
    pause
    exit /b 1
)

where python >nul 2>nul
if errorlevel 1 (
    echo 未检测到 Python。
    echo 请先安装 Python 3.10 或以上版本，并勾选 Add Python to PATH。
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] 正在安装/检查 Python 依赖...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo 依赖安装失败，请检查网络或 Python/pip 是否可用。
    pause
    exit /b 1
)

echo.
echo [2/4] 正在检查数据库连接...
python tools\check_db.py
if errorlevel 1 (
    echo.
    echo 数据库还不能使用，开始初始化数据库。
    echo 需要输入对方电脑 MySQL 的 root 密码。
    echo 如果没有安装 MySQL，请先安装 MySQL 8.0。
    echo.
    python tools\init_database.py
    if errorlevel 1 (
        echo 数据库初始化失败，请确认 MySQL 已启动、端口是 3306、密码正确。
        pause
        exit /b 1
    )
)

echo.
echo [3/4] 正在启动系统...
echo 请不要关闭这个窗口，关闭窗口系统也会停止。
echo.
start "" "http://127.0.0.1:8001/"

echo [4/4] 浏览器已打开。如果页面没出来，请手动访问：
echo http://127.0.0.1:8001/
echo.
python main.py

pause
