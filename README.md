# LAAP — Living Agent Application Protocol

LAAP（Living Agent Application Protocol）是 LAAP 生态的开放协议与参考实现仓库：定义私人 Agent、应用、设备与服务之间可验证、可授权、可追踪地交换身份、能力、任务上下文（Cognitive Stream Frame, CSF）和结果事件的契约。

> 状态：规范基线与参考实现。规范边界见 [docs/laap-protocol-charter.md](docs/laap-protocol-charter.md)；不代表所有能力已经实现或通过互操作认证。

## 本仓库负责

- 身份与信任：Agent / App / Device 身份、签名、凭证、撤销与委托
- Capability Manifest：能力发现、版本、输入输出 schema、权限与数据分类
- Cognitive Stream Frame（CSF）与任务连续性
- 事件 / 结果 / 授权 / 产物引用契约
- SDK、JSON Schema、测试向量与参考实现

## 明确边界

- 认知规划与决策权威在 NEXUS（`laap-AGI`）；本仓库定义协议，不实现第二套通用大脑。
- 私人 Agent 产品与运行时是 LAAPer（`laaper`），消费协议但不拥有协议标准。
- 生态的主责登记与跨仓库集成契约由 `LAAP-Ecosystem-` 维护。
- 本仓库不保存用户全部记忆、不直接扣款、不驱动物理执行器、不声称协议本身创造主观意识。

## 代码与文档

- `laap/`：协议参考实现（Python）。
- `docs/`：规范与治理文档。
- 许可证：见 [LICENSE](LICENSE) 文件（当前为 AGPL-3.0）。
