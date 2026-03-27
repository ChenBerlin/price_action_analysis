---
name: pa-analysis
description: Use this skill when the user requests PA（Price Action）候选分析、每日流程触发、或读取 PA 候选池工具结果。
---

# PA Analysis Skill (Skeleton)

## Purpose

该 skill 为 OpenClaw agent 提供调用 `pa-trading-assistant` 后端工具的基础流程。

## Available Tools (Current Stubs)

1. `run_daily_pipeline`
   - 输入：`trading_date`（可选，`YYYY-MM-DD`）
   - 作用：触发每日 PA pipeline（当前为 mock/stub）

2. `list_pa_candidates`
   - 输入：`limit`（可选，默认 20）
   - 作用：返回候选池列表（当前为 mock/stub）

## Suggested Agent Workflow

1. 如用户要求“刷新/跑今日流程”，先调用 `run_daily_pipeline`。
2. 然后调用 `list_pa_candidates` 获取候选结果。
3. 将候选按 score 进行解释性摘要输出（不做自动交易）。

## Constraints

- 不执行自动下单。
- 不承诺收益。
- 当前数据均可能来自 stub，需在输出中提示“演示数据”。

## TODO

- 对接真实 MCP 协议字段与鉴权。
- 增加多 agent 协作路由（研究员/风控/组合层）。
- 增加真实 PA 特征解释模板。
