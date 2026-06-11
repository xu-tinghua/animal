@echo off
chcp 65001 >nul
echo 正在检查 8001 端口上的旧服务...

set FOUND=
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8001" ^| findstr "LISTENING"') do (
    set FOUND=1
    set PID=%%a
)

if not defined FOUND (
    echo 没有发现占用 8001 的旧服务。
    pause
    exit /b 0
)

echo 发现 8001 端口正在被进程 %PID% 占用。
choice /c YN /m "是否关闭这个旧服务"
if errorlevel 2 (
    echo 已取消。
    pause
    exit /b 1
)

taskkill /PID %PID% /F
echo 已关闭旧服务。现在可以运行 0_一键运行.bat。
pause
