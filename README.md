# PortPilot

[下载 Windows x64 免安装版](https://github.com/ALT-s25/port-pilot/releases/download/v0.3.0/PortPilot.exe) · [打开源码实验课](LESSON.md)

双击启动。程序未签名。下文中 Python 安装步骤仅用于源码版。

Windows 本机 TCP 监听端口查询工具。显示绑定地址、端口、PID 与进程名称，支持 IPv6。

## 打开桌面版

仅支持 Windows。安装含 Tkinter 的 Python 3.10 或更新版本。点击仓库右上方 **Code → Download ZIP**，解压后双击 **start.cmd**。也可以在项目目录运行 `python gui.py`。

## 第一次使用

启动 PromptShelf 后查询 8765。若它正在运行，通常能看到 python 和进程编号。停止服务再查一次，对照两次结果。



示例输出（实际内容取决于本机）

```text
PORT    PID      ADDRESS       PROCESS
8765    1234     127.0.0.1     python
```

查不到结果时先确认服务已经启动。UDP 不在查询范围内。若提示 CIM 权限错误，请检查本机系统策略。想一想，为什么只匹配字符串 80 会误选 8080？

## 代码如何工作

PowerShell 的 Get-NetTCPConnection 找出 TCP 监听项，OwningProcess 对应进程编号。Get-Process 提供名称。Python 解析 JSON，再按端口号精确筛选。

## 使用

在 Windows 10/11 上运行 `python main.py` 查看全部监听项，或 `python main.py 8765` 筛选端口。使用系统自带 PowerShell，仅读取本机状态。进程退出或权限不足时名称可能为空。

## 测试

使用 Python 3.10+，无需第三方依赖。运行 `python -m unittest`。
