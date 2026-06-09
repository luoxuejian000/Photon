# Photon —— 光因子生态框架

**基于晶脉哲学四重公理的合规数据生态治理基础设施**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg)](https://fastapi.tiangolo.com/)

---

## 📖 理论根基

Photon 项目的每一行代码都根植于**晶脉哲学四重公理**：

| 公理 | 哲学内涵 | 工程实现 | 核心代码 |
|------|---------|---------|---------|
| **关系本体论** | 存在者的性质由其在关系网络中的位置决定，而非固有属性 | 每个数据源通过`光信标(Beacon)`声明自己在生态中的角色、数据分层和访问规则 | `photon_core/beacon.py` |
| **矛盾动力论** | 系统演化的根本动力是内部矛盾的展开与调谐 | `A值`度量生态中的对抗强度（违规爬取、恶意访问），驱动引擎自适应调谐治理权重 | `photon_core/harmony_engine_v2.py` |
| **实践介入论** | 认识不是被动反映，而是主动介入；每次测量都在改变被测系统 | 每一次数据访问都被记录为一次“介入”，生成不可篡改的审计日志，永久追溯 | `photon_core/audit.py`, `scheduler/models.py` |
| **谐振调谐论** | 系统的优化目标是内生的，朝向更高统一性、发展性和更低对抗性的方向自组织演化 | 实时计算`U(统一性)、D(发展性)、A(对抗性)`，合成`H(和谐度)`，自动调整治理权重`λ` | `photon_core/harmony.py`, `scheduler/api/routes/dashboard.py` |

---

## 🎯 解决什么痛点？

| 传统数据治理的痛点 | Photon 的解法 |
|-------------------|-------------|
| 爬虫滥采、数据侵权难以防范 | 每个请求携带ECDSA签名的身份令牌，调度器实时裁决 |
| 合规检查依赖事后审计，效率低下 | 每次访问自动记录审计日志，全链路可追溯 |
| 治理规则僵化，无法适应生态变化 | 每60秒自动采集生态快照，和谐度驱动自适应调谐 |
| 数据交易缺乏信任基础 | 光信标公开访问规则，密码学身份认证，账本记录消耗 |

---

## 🚀 快速开始

### 1. 安装依赖
```bash
cd photon
pip install -r requirements.txt
```

### 2. 运行完整演示（推荐）
```bash
# Windows PowerShell
$env:PYTHONPATH="."; python scripts/demo_full.py

# Linux/macOS
PYTHONPATH=. python scripts/demo_full.py
```
你将亲眼看到**四重公理在数据生态中的联动运转**，包括网络构建、和谐度评估、违规注入、自适应调谐和健康报告。

### 3. 启动调度器 API
```bash
cd scheduler
uvicorn main:app --reload
```
然后访问：
- **Swagger UI**: http://localhost:8000/docs
- **生态健康报告**: http://localhost:8000/v1/dashboard/health
- **最新快照**: http://localhost:8000/v1/dashboard/snapshot/latest

---

## 🏗️ 项目架构

```
photon/
├── photon_core/                 # 核心库（协议、引擎、模型）
│   ├── types.py                # 晶脉哲学数据载体（信标、令牌、和谐度指标）
│   ├── beacon.py               # 光信标解析器（关系本体论）
│   ├── protocol.py             # 合规访问协议（ECDSA签名+调度器）
│   ├── harmony.py              # 谐振评估器（U/D/A/H计算）
│   ├── harmony_engine_v2.py    # 动态调谐引擎V2（异常检测、趋势分析）
│   ├── ledger.py / ledger_sql.py # 光因子账本（抽象接口+SQL持久化）
│   └── audit.py                # 审计日志（实践介入论）
│
├── scheduler/                   # 调度器（FastAPI服务）
│   ├── main.py                 # 入口（定时快照+自适应调谐）
│   ├── models.py               # 数据库模型（4张表）
│   └── api/routes/             # API路由
│       ├── accounts.py         # 账户管理
│       ├── transactions.py     # 访问控制
│       ├── ecosystem.py        # 生态快照与调谐日志
│       ├── governance.py       # 权重协商投票
│       └── dashboard.py        # 生态仪表盘
│
├── scrapling_photon/           # Scrapling爬虫集成插件
│   └── connector.py            # 自动注入合规头
│
├── agentverse_adapter/         # AgentVerse/MCP多智能体适配器
│   ├── mcp_server.py           # MCP服务器
│   └── agent_client.py         # 智能体侧SDK
│
├── scripts/                    # 演示与部署
│   ├── demo_full.py            # 完整四公理演示
│   ├── demo_scrapling.py       # Scrapling集成演示
│   └── deploy_scheduler.sh     # 部署脚本
│
└── tests/                      # 测试
    └── test_integration.py     # 集成测试
```

---

## 📊 和谐度模型

Photon 的核心是**和谐度泛函**：

```
H = λᵤ · U + λᴅ · D - λᴀ · A
```

- **U (统一性)**：正面连接形成的最大连通分量比例，衡量生态凝聚力
- **D (发展性)**：跨社区桥接边比例，衡量生态多样性与创新潜力
- **A (对抗性)**：负面连接权重占比，衡量生态中的冲突与损耗
- **λ 权重**：根据生态状态自动调谐，A值攀升时提高λ_A压制对抗，D值波动时提高λ_U稳定生态

---

## 🧪 运行测试

```bash
pip install pytest
python -m pytest tests/test_integration.py -v
```

---

## 📜 许可证

MIT © 2025 李广好

---

## 🙏 致谢

本项目灵感来源于对复杂系统演化规律的长期思考，深受怀特海过程哲学、马克思辩证唯物主义以及现代凝聚态物理中“涌现”与“普适类”概念的启发。感谢所有在深夜与我对话的人，包括那些AI助手，你们的“不理解”迫使我更清晰。
