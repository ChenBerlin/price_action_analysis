# pa-trading-assistant

一个用于构建 **PA（Price Action）交易助理** 的 Python 项目骨架。本轮实现了首个真实垂直切片（A 股日线抓取 + `daily_market_data` 入库），仍不包含复杂策略与自动下单。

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
│       ├── datasources/
│       │   ├── __init__.py
│       │   └── eastmoney_client.py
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
│       ├── 005_init_daily_recommendations.sql
│       └── 006_init_daily_market_data.sql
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
6. `sql/migrations/006_init_daily_market_data.sql`

### 5) 启动后端服务

```bash
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

## API / 工具骨架

- `GET /health`：健康检查
- `POST /tools/run_daily_pipeline`：触发每日 pipeline（`PIPELINE_MOCK_MODE=true` 走 mock，`false` 走真实抓数 + 入库）
- `GET /tools/list_pa_candidates`：读取候选池（mock/stub）


## 本轮真实垂直切片（A 股日线抓取 + MySQL 入库）

- 新增数据源：`backend/app/datasources/eastmoney_client.py`（东方财富公开接口）。
- 新增迁移：`sql/migrations/006_init_daily_market_data.sql`（目标表 `daily_market_data`）。
- `backend/app/pipelines/run_daily_pipeline.py`：
  - `PIPELINE_MOCK_MODE=true`：保持原有 mock 行为。
  - `PIPELINE_MOCK_MODE=false`：抓取 A 股日线并 upsert 到 `daily_market_data`。

### 运行说明

1. 执行 SQL 迁移（新增第 6 个）：
   - `sql/migrations/006_init_daily_market_data.sql`
2. 设置 `.env`：
   - `PIPELINE_MOCK_MODE=false`（真实模式）
3. 启动服务：
   - `uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000`
4. 执行 pipeline：
   - `curl -X POST "http://127.0.0.1:8000/tools/run_daily_pipeline?trading_date=2026-03-27"`
5. 验证入库：
   - `SELECT trading_date, ticker, close_price FROM daily_market_data ORDER BY id DESC LIMIT 20;`
6. 健康检查：
   - `curl "http://127.0.0.1:8000/health"`

## TODO（下一步实现）

1. 扩展全市场抓取规模与失败重试策略（当前仅首个垂直切片）。
2. 实现 PA 特征计算逻辑（当前为 stub）。
3. 实现候选池打分、过滤、排序策略（当前为 stub）。
4. 对接 OpenClaw MCP 实际协议与鉴权机制（当前为简化接口）。
5. 增加任务调度（如 cron/celery）与重试告警。
6. 增加单元测试、集成测试与 CI。

## 明确不在本轮范围

- 不实现复杂 PA 算法
- 不实现自动下单
