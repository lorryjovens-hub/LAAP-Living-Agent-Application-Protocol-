# tools/

## laap-doctor

给 macOS 客户端做一次只读体检：进程、端口、`/health`、对话模型与密钥、模型可用性、本机视觉（ollama）、抓帧程序与残留进程、状态体积、日志异常。

```bash
python3 tools/laap-doctor          # 人读
python3 tools/laap-doctor --json   # 机器读，有 bad 项时退出码 1
```

只依赖标准库；唯一外部请求是向供应商拉一次 `/v1/models` 清单。默认路径为
`~/Library/Application Support/laap-agent`（DMG 安装的客户端），源码部署请改 `BASE`。
