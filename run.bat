@echo off
echo 启动中国历史地图应用...

:: 激活虚拟环境
call venv\Scripts\activate.bat

:: 运行应用
python main.py

:: 保持窗口打开
pause
