# PortPilot 源码实验课

## 先做一次预测

启动 PromptShelf，查询 8765，记录 PID。关闭 PromptShelf 的服务窗口再查询。若端口消失，说明之前确实有服务监听。

## 沿着代码找答案

打开 **main.py → QUERY → select**，先找到处理输入的函数，再观察返回值。

端口是网络服务的入口，PID 标识进程。QUERY 用进程号索引名称，再把监听项转为 JSON。Python 将端口解析为整数后精确比较，避免把 80 匹配到 8080。

## 动手验证

为 select 增加两个同端口、不同地址的测试数据。预期查询该端口能保留两行。进程可能在两次查询间退出，因此名称允许为空。

## 检查改动

在项目根目录运行 `python -m unittest`。写下预期结果、实际结果和能解释差异的那一行代码。

## 从源码自行打包

在 Windows 项目目录运行以下命令。

```powershell
python -m pip install pyinstaller==6.22.3
python -m PyInstaller --onefile --name PortPilot --windowed gui.py
```

发布文件的 SHA-256 为 `1509510c7d39f11d3d1071627fed927bc2f293e5cfedd26fe3e803fdc842addb`。本地重建的二进制哈希可能不同。
