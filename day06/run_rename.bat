@echo off
echo 正在以管理员身份运行注册表重命名脚本...
echo 请确认您要将注册表中所有的"徐培皓"替换为"XPH"
echo.
pause
cd /d "F:\0资料\Python\day06"
python rename_registry.py
echo.
echo 脚本执行完成，按任意键退出...
pause >nul