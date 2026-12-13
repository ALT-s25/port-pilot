# PortPilot

Windows 本机 TCP 监听端口查询工具。显示绑定地址、端口、PID 与进程名称，支持 IPv6。

## 使用

在 Windows 10/11 上运行 `python main.py` 查看全部监听项，或 `python main.py 8765` 筛选端口。使用系统自带 PowerShell，仅读取本机状态。进程退出或权限不足时名称可能为空。

## 测试

使用 Python 3.10+，无需第三方依赖。运行 `python -m unittest`。
