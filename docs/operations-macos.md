# LAAP 操作手册（macOS 客户端版 · 实测）

> 对象：从 DMG 安装的 `/Applications/LAAP.app`（本机版本 0.16.0）。
> 与源码部署（`aris_brain/` 那套）不同：客户端没有 watchdog 脚本、没有 `LAAP_MODELS_DIR`，记忆与配置都在 `~/Library/Application Support/laap-agent/`。
> 本文每条命令都在 macOS 15+ / LAAP 0.16.0 上实跑过。

## 0. 一条命令体检

```bash
"$HOME/Library/Application Support/laap-agent/bin/laap-doctor"
```

输出 15 项：进程、端口、健康接口、对话模型、密钥、模型可用性、本机视觉、抓帧程序、残留进程、状态体积、日志异常。带 `--json` 可直接喂给监控。

## 1. 启动与唤醒

```bash
open -a "/Applications/LAAP.app"
```

界面里的「唤醒」走的是 `POST /v1/bootstrap`（带 `user_name`）。**客户端首次启动已自动完成**，不要在已有人格的前提下重复调用，否则可能重建身份束。

## 2. 健康检查与状态

```bash
curl http://127.0.0.1:11546/health
```

返回示例（实测）：

```json
{"status":"ok","version":"0.16.0","agent_id":"b6ffac2800bb","state_dir":"/Users/<你>/Library/Application Support/laap-agent/state"}
```

其余常用只读接口：

| 用途 | 请求 |
|---|---|
| 当前人格/会话列表 | `GET /v1/conversations` |
| 已装配的供应商 | `GET /v1/providers` |
| 权限（录屏、自动化） | `GET /v1/macos/permissions` |
| 话筒与语音识别授权 | `GET /v1/voice/mic` |

注意：`/v1/models` 返回的是内核「自模型」（`laap-core` / `laap-qre` / `laap-rules`），**不是**对话模型；对话模型看 `/v1/providers` 或设置页。

## 3. 日常运维

### 重启服务

```bash
kill -TERM $(pgrep -f "MacOS/LAAP$" | head -1)
sleep 3
open -a "/Applications/LAAP.app"
```

重启后等 14–16 秒再访问接口，桌面宠物的窗口也在这一批起来。

### 看日志

```bash
tail -f "$HOME/Library/Application Support/laap-agent/laap-app.log"
```

日志里能看到访问码、本机查看地址（`http://127.0.0.1:11546/m`）、桌宠 pid。

### 备份记忆

```bash
cd "$HOME/Library/Application Support/laap-agent"
cp -R state "state.bak-$(date +%Y%m%d-%H%M)"
```

关键文件：`state/state.json`（运行态与认知状态，单文件 27MB 量级）、`state/conversations.json`、`state/memory-ch-*.json`、`state/memory-vectors-ch-*.json`、`state/characters.json`。
整目录实测约 96MB，`state.json` 长期增长，超过 80MB 建议先备份再清理旧会话。

### 清残留抓帧进程

视频/看看我用的抓帧程序如果不正常退出，会一直占着摄像头（指示灯常亮）：

```bash
pkill -f "LAAPEye.*laap-live-"
```

正常挂断时客户端已自动清理，这条只用于异常场景。

## 4. 换模型

三个地方要看，缺一处就会出现「改了没生效」：

1. `~/Library/Application Support/laap-agent/.env` 里的 `LAAP_MODEL` 与 `LAAP_TIMEOUT`
2. 运行态 `state/state.json` → `config.llm.model`（以它为准，界面保存时写这里）
3. 界面：设置 → 适配器 → 模型标识（可手填，不限于下拉里的默认值）

也可以用接口一次改完（立即生效，不需重启）：

```bash
curl -X POST http://127.0.0.1:11546/v1/adapter \
  -H "Content-Type: application/json" \
  -d '{"provider":"deepseek","base_url":"https://api.deepseek.com","model":"deepseek-flash","temperature":0.7,"timeout":45}'
```

实测（同一组问题，API 侧计时）：`deepseek-flash` 平均 1.4 秒；`deepseek-v4-pro` 平均 4.5 秒且会先产 `reasoning_content`（思维链），`max_tokens` 偏小时正文可能为空。日常对话选 flash，长分析再切 pro 并把超时放到 120。

模型清单以你的 key 实际能调到为准：

```bash
KEY=$(python3 -c "import json;print(json.load(open('$HOME/Library/Application Support/laap-agent/credentials.json'))['api_key'])")
curl -s https://api.deepseek.com/v1/models -H "Authorization: Bearer $KEY"
```

`deepseek-chat` 已不在清单里，沿用旧配置会指向一个下线别名。

## 5. 感知能力（看一眼 / 看看我 / 视频）

- 三者的画面**都只在本机**处理：抓帧程序 `bin/LAAPEye.app` 落图到 `/tmp/laap-live-*`，本机 `ollama` 的 `qwen2.5vl:3b` 读成中文描述，再当资料交给对话模型。对话模型是纯文本的，图片本身发不出去。
- 摄像头授权只认 bundle id `app.laap.eye`：**换二进制后重新 adhoc 签名不必重新授权**，但另建新 bundle id 会永远卡在系统弹窗。
- 视频模式一轮连拍 24 帧（间隔 1.2 秒），前端取最新帧，实测约 1.5 秒一帧；挂断会立刻杀掉抓帧进程。
- 麦克风：`GET /v1/voice/mic` 应为 `authorized`；说话走 `POST /v1/voice/mic/start` + `POST /v1/voice/stt`（参数名 `audio_b64`，传路径会报 `convert_failed`）。

## 6. 故障排查

| 现象 | 先看这里 |
|---|---|
| 打不开 / 白屏 | `tail -100 laap-app.log`；`lsof -iTCP:11546 -sTCP:LISTEN` |
| 回复很慢或空白 | 设置→适配器里的模型是否还存在；超时是否 <10 秒；`max_tokens` 是否被思维链占满 |
| 摄像头指示灯常亮 | `pkill -f "LAAPEye.*laap-live-"` |
| 她说「没找到 xxx 这个人」 | 意图路由把词截断了（例如「换了模型之后」被当成切换角色）；换一种说法即可，属已知问题 |
| 记忆像丢了 | `state/characters.json` 的 active 与 `state/characters.active.lock` 是否一致 |

## 7. 与源码部署的差异（对照旧文档）

| 旧手册（源码树） | 客户端实际 |
|---|---|
| `python aris_brain/aris_watchdog.py logs` | `tail -f .../laap-agent/laap-app.log` |
| `python aris_brain/aris_watchdog.py restart` | `kill -TERM $(pgrep -f "MacOS/LAAP$")` + `open -a` |
| 记忆 `aris_brain/state/memory/` | `.../laap-agent/state/` |
| `LAAP_MODELS_DIR` 指向权重目录 | 不存在该变量；`.../laap-agent/models/` 只放音色 wav，语言模型走 API、视觉走 ollama |

`aris_brain/` 只属于源码部署，客户端里没有这个目录。
