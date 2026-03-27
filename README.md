# pa-trading-assistant

一个用于构建 **PA（Price Action）交易助理** 的 Python 项目骨架。本轮仅提供可扩展的工程结构和 stub 接口，不包含真实抓数、复杂策略、自动下单。

## 技术栈

- Python 3.11+
- FastAPI（后端服务）
- SQLAlchemy + PyMySQL（MySQL 连接）
- 本机 MySQL（数据存储）

## 目录结构

```text
.
├── backend/
│   └── app/
│       ├── core/
│       │   ├── config.py
│       │   └── db.py
│       ├── mcp/
│       │   └── server.py
│       ├── pipelines/
│       │   └── run_daily_pipeline.py
│       ├── tools/
│       │   ├── list_pa_candidates.py
│       │   └── run_daily_pipeline.py
│       └── main.py
├── openclaw/
│   └── skills/
│       └── pa_analysis/
│           └── SKILL.md
├── sql/
│   └── migrations/
│       ├── 001_init_market_data.sql
│       ├── 002_init_pa_features.sql
│       ├── 003_init_pa_candidates.sql
│       ├── 004_init_user_profiles.sql
│       └── 005_init_daily_recommendations.sql
├── .env.example
└── pyproject.toml
```

## 快速开始

### 1) 创建并激活虚拟环境

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### 2) 安装依赖

```bash
pip install -U pip
pip install -e .
```

### 3) 配置环境变量

```bash
cp .env.example .env
# 按实际 MySQL 信息修改 .env
```

### 4) 初始化数据库（手动执行 migrations）

按顺序在 MySQL 中执行：

1. `sql/migrations/001_init_market_data.sql`
2. `sql/migrations/002_init_pa_features.sql`
3. `sql/migrations/003_init_pa_candidates.sql`
4. `sql/migrations/004_init_user_profiles.sql`
5. `sql/migrations/005_init_daily_recommendations.sql`

### 5) 启动后端服务

```bash
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

## API / 工具骨架

- `GET /health`：健康检查
- `POST /tools/run_daily_pipeline`：触发每日 pipeline（mock/stub）
- `GET /tools/list_pa_candidates`：读取候选池（mock/stub）

## TODO（下一步实现）

1. 接入真实 A 股行情与 K 线数据源（当前为 stub）。
2. 实现 PA 特征计算逻辑（当前为 stub）。
3. 实现候选池打分、过滤、排序策略（当前为 stub）。
4. 对接 OpenClaw MCP 实际协议与鉴权机制（当前为简化接口）。
5. 增加任务调度（如 cron/celery）与重试告警。
6. 增加单元测试、集成测试与 CI。

## 明确不在本轮范围

- 不实现真实抓数逻辑
- 不实现复杂 PA 算法
- 不实现自动下单
