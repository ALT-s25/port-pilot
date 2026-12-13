import argparse
import json
import subprocess

QUERY = """
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = 'Stop'
$names = @{}
Get-Process | ForEach-Object { $names[$_.Id] = $_.ProcessName }
$ports = Get-NetTCPConnection -State Listen | Sort-Object LocalPort |
    Select-Object LocalAddress,LocalPort,OwningProcess,@{n='Name';e={$names[[int]$_.OwningProcess]}}
ConvertTo-Json -InputObject @($ports) -Compress
"""


def select(rows, port):
    return [row for row in rows if port is None or row["LocalPort"] == port]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("port", nargs="?", type=int)
    args = parser.parse_args()
    if args.port is not None and not 1 <= args.port <= 65535:
        parser.error("端口范围 1–65535")
    try:
        raw = subprocess.check_output(["powershell.exe", "-NoProfile", "-Command", QUERY], timeout=30)
        rows = select(json.loads(raw), args.port)
    except (OSError, subprocess.SubprocessError, ValueError) as error:
        raise SystemExit(f"无法读取 Windows TCP 列表 {error}")
    print(f"{'PORT':7} {'PID':8} {'ADDRESS':28} PROCESS")
    for r in rows:
        print(f"{r['LocalPort']:<7} {r['OwningProcess']:<8} {r['LocalAddress']:<28} {r['Name'] or '-'}")
    if not rows:
        print("没有匹配的监听项")
