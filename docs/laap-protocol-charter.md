# LAAP Living Agent Application Protocol：职责与路线规划

> 状态：架构规划基线（2026-12-14）。本文定义目标边界，不代表所有能力已经实现或通过互操作认证。

## 1. 项目使命
本仓库负责定义并维护 LAAP 生态的开放协议规范与参考实现，让私人 Agent、应用、服务、开发工具、云端运行时和物理设备以可验证、可授权、可追踪的方式交换身份、能力、任务上下文、认知流帧和结果事件。协议层不争夺 NEXUS 的认知决策职责，也不替代各应用的业务逻辑。

## 2. 核心职责
1. 身份与信任：Agent/App/Device 身份声明、密钥轮换、签名、凭证、撤销、委托关系和信任等级。
2. 能力发现与协商：Application Capability Manifest，描述能力 ID、输入输出 schema、版本、权限、数据分类、执行环境、SLO 与兼容性。
3. Cognitive Stream Frame（CSF）：标准化跨应用认知流帧，携带任务目标、上下文引用、来源、序列、路由、权限声明、期限、幂等键和追踪信息。
4. 任务连续性：创建、交接、挂起、恢复、取消、补偿、结果确认和跨设备续接。
5. 事件与结果协议：统一事件封套、错误分类、进度、产物引用、证据、签名和回放语义。
6. 安全与治理：授权范围、用户同意、策略决策、人工审批、撤销、审计和紧急停止。
7. SDK 与参考实现：语言绑定、兼容性测试、协议示例和迁移工具。

## 3. 明确边界
NEXUS/LAAP-AGI 是认知规划与决策权威；本仓库定义协议，不再实现第二套通用大脑。LAAPer 是私人 Agent 产品与运行时，消费协议但不拥有协议标准。Mobile、Design、Game、Hardware SDK 是能力提供方。Official 是账户、目录和控制面；支付清算由 LAAP-pay 负责。MCP/A2A/WebSocket/HTTP 是可选传输或工具互操作适配，不等于 LAAP 语义协议本身。

## 4. 核心规范对象
AgentIdentity、ApplicationIdentity、DeviceIdentity、CapabilityManifest、CognitiveStreamFrame、TaskEnvelope、AuthorizationGrant、ConsentReceipt、ArtifactReference、ResultFrame、AuditRecord、ProtocolError。CSF 至少包含 frame_id、stream_id、task_id、issuer、issued_at、expires_at、sequence、source、target、intent、context_refs、capability、authorization_ref、idempotency_key、trace 和 payload。大对象使用受控 ArtifactReference；不得将私有长期记忆、密钥或隐式推理全文塞入帧。

## 5. 安全原则
默认拒绝、能力最小化、授权可撤销、高影响操作显式确认。协议签名只证明来源完整性，不自动证明内容真实或授权有效。时间戳、序列号、nonce、幂等键共同防重放；授权绑定主体、资源、动作、期限和受众。传输加密、静态加密、密钥托管、租户隔离、敏感字段分级和审计留存分别设计。物理执行、支付、发布、删除、外发消息必须走独立策略门和执行回执。

## 6. 版本与兼容性
采用 SemVer；schema 明确协议版本。新增可选字段优先向后兼容；删除或语义变更必须主版本升级并提供迁移期。每个 SDK 发布 conformance suite，覆盖 schema、签名、撤销、重放、超时、幂等、权限拒绝、跨版本协商和回放。

## 7. 路线图
P0 冻结身份、Capability Manifest、Event Envelope、CSF v0.1 和威胁模型。P1 提供 Python/TypeScript SDK、JSON Schema、签名验证库、测试向量和示例应用。P2 建立跨应用任务交接、断点恢复、结果回传和审计链。P3 接入设备适配、离线缓存、联邦发现和可信执行声明。P4 建立公开规范治理、第三方兼容认证和生态版本矩阵。

## 8. 验收标准
每项规范均有 schema、字段语义、状态机、威胁分析、正反测试向量、至少两个独立实现的互通记录和迁移说明。未完成互通测试的能力标注 Draft/Experimental。

## 9. 非目标
不训练基础模型、不保存用户全部记忆、不替代应用市场、不直接扣款、不直接驱动物理执行器、不声称协议本身创造主观意识。