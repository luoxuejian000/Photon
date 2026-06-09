# Photon —— 光因子生态框架

**晶脉哲学驱动的合规数据生态治理系统**

## 理论根基

| 公理 | 工程实现 | 核心代码 |
|------|---------|---------|
| 关系本体论 | 光信标定义数据源在生态网络中的位置 | `photon_core/beacon.py` |
| 矛盾动力论 | A值度量生态对抗强度，驱动自适应调谐 | `photon_core/harmony_engine_v2.py` |
| 实践介入论 | 每次数据访问都是对生态的介入，全审计日志 | `photon_core/audit.py` + `scheduler/models.py` |
| 谐振调谐论 | H值评估生态健康度，自动调谐权重λ | `photon_core/harmony.py` + `scheduler/api/routes/dashboard.py` |

## 快速开始

pip install -r requirements.txt
cd scheduler && uvicorn main:app --reload

## API 文档

启动后访问 http://localhost:8000/docs 查看 Swagger UI。
