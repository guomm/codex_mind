# 短线交易辅助平台项目骨架设计

## 1. 目标

本项目骨架用于落地短线交易辅助平台第一版 MVP。

第一版目标是先跑通完整闭环：

```text
定时获取数据 -> 本地落库 -> 标准化 -> 指标计算 -> 规则诊断 -> Streamlit 查看 -> 规则调整 -> 手动重算
```

第一版不做自动交易、不做实时高频提醒、不接入账户、不接入龙虎榜和机构席位。

## 2. 技术栈

- 后端：Python 3.12 + FastAPI。
- ORM 和迁移：SQLAlchemy 2.x + Alembic。
- 数据库：SQLite 起步，后续可迁移 PostgreSQL。
- 数据获取：AkShare 第一优先，Tushare 预留适配器。
- 定时任务：系统 `crontab` 调用后端 CLI 命令。
- 前端：Streamlit。
- 图表：Streamlit 原生图表起步，后续可按需接入 ECharts 或 Plotly。
- 后端包管理：`uv` 或 `pip-tools`。
- 前端依赖管理：复用 Python 虚拟环境和 `apps/streamlit/requirements.txt`。

## 3. 目录结构

```text
codex_mind/
  apps/
    api/
      app/
        main.py
        settings.py
        db/
          session.py
          base.py
          migrations/
        models/
          data_source.py
          fetch_batch.py
          market_data.py
          indicators.py
          diagnosis.py
          rules.py
          annotations.py
        schemas/
          market.py
          rules.py
          diagnosis.py
          annotations.py
        api/
          routes/
            health.py
            data_tasks.py
            market.py
            rules.py
            diagnosis.py
            annotations.py
            watchlist.py
        services/
          data_fetch/
            orchestrator.py
            adapters/
              akshare_adapter.py
              tushare_adapter.py
              eastmoney_adapter.py
              ths_adapter.py
              kaipanla_adapter.py
          normalize/
            stock_daily.py
            index_daily.py
            limit_up.py
            themes.py
          indicators/
            calculator.py
            market_phase.py
            emotion.py
            capital_style.py
            theme.py
            stock.py
          rules/
            engine.py
            expression.py
            default_rules.py
          diagnosis/
            runner.py
            explanation.py
            diff.py
          annotations/
            resolver.py
        cli/
          main.py
          commands/
            fetch_after_close_base.py
            fetch_short_term_sentiment.py
            fetch_evening_supplement.py
            run_daily_diagnosis.py
            recalculate.py
        tests/
          unit/
          integration/
      alembic.ini
      pyproject.toml

    streamlit/
      app.py
      requirements.txt
      pages/
        1_市场状态.py
        2_数据任务.py
        3_规则配置.py
        4_诊断解释.py
        5_人工标注.py
        6_题材.py
        7_观察池.py

  config/
    data_sources.yaml
    default_rules.yaml
    crontab.example

  docs/
    architecture/
      project-skeleton.md
    plans/
      2026-04-10-short-term-stock-platform-design.md

  scripts/
    dev-api.ps1
    dev-streamlit.ps1
    migrate.ps1
```

## 4. 后端分层

### 4.1 `models/`

数据库实体，只定义表结构和基础关系，不放复杂业务逻辑。

第一版核心模型：

- `DataSource`
- `DataFetchBatch`
- `StockDailyBar`
- `IndexDailyBar`
- `LimitUpRecord`
- `StockThemeMapping`
- `DailyMarketSnapshot`
- `DerivedIndicator`
- `MarketDiagnosis`
- `MarketEvent`
- `ThemeScore`
- `WatchlistCandidate`
- `RuleSet`
- `RuleDefinition`
- `DiagnosisRun`
- `DiagnosisDiff`
- `ManualAnnotation`
- `DiagnosisExplanation`

### 4.2 `schemas/`

API 输入输出 DTO。

职责：

- 定义前端需要的响应结构。
- 隔离数据库模型和 API 输出。
- 控制字段暴露，避免把内部字段直接传给前端。

### 4.3 `api/routes/`

FastAPI 路由层。

职责：

- 参数校验。
- 调用服务层。
- 返回统一响应。

路由层不写指标计算、规则判断和数据抓取逻辑。

### 4.4 `services/data_fetch/`

数据抓取编排层。

职责：

- 根据数据类型选择数据源。
- 调用对应适配器。
- 记录 `DataFetchBatch`。
- 保存原始响应和标准化数据。
- 处理失败重试和备用源。

### 4.5 `services/data_fetch/adapters/`

数据源适配器。

第一版优先级：

1. `akshare_adapter.py`
2. `tushare_adapter.py`
3. `eastmoney_adapter.py`
4. `ths_adapter.py`
5. `kaipanla_adapter.py`

适配器只负责“取数据 + 转成中间结构”，不直接做交易判断。

### 4.6 `services/normalize/`

数据标准化层。

职责：

- 统一股票代码格式。
- 统一交易日期格式。
- 统一字段名称和单位。
- 处理缺失字段。
- 写入标准化数据表。

### 4.7 `services/indicators/`

指标计算层。

职责：

- 从标准化数据计算 `DerivedIndicator`。
- 生成行情、情绪、资金风格、题材和个股观察池所需指标。
- 为规则引擎提供稳定输入。

规则引擎只能引用 `DerivedIndicator` 和少量标准字段，不能直接引用原始 API 响应。

### 4.8 `services/rules/`

规则引擎层。

职责：

- 加载当前生效 `RuleSet`。
- 解析 `RuleDefinition` 的结构化条件。
- 执行规则打分。
- 生成规则命中结果。
- 为诊断解释提供输入。

第一版不允许在 Streamlit 规则配置中执行任意 Python 代码，只支持受限操作符。

### 4.9 `services/diagnosis/`

诊断编排层。

职责：

- 执行每日诊断。
- 执行手动重算。
- 写入 `MarketDiagnosis`、`MarketEvent`、`ThemeScore`、`WatchlistCandidate`。
- 写入 `DiagnosisExplanation`。
- 写入 `DiagnosisDiff`。

### 4.10 `services/annotations/`

人工标注解析层。

职责：

- 读取 `ManualAnnotation`。
- 处理人工标注优先级。
- 防止重算覆盖人工确认数据。
- 将人工确认结果输入诊断流程。

## 5. CLI 命令

`crontab` 不直接调用内部函数，而是调用稳定 CLI。

命令形式：

```bash
python -m app.cli fetch-after-close-base --trade-date today
python -m app.cli fetch-short-term-sentiment --trade-date today
python -m app.cli fetch-evening-supplement --trade-date today
python -m app.cli run-daily-diagnosis --trade-date today
python -m app.cli recalculate --start-date 2026-04-01 --end-date 2026-04-10
```

每个命令必须：

- 解析 `today` 为最近交易日。
- 通过交易日历判断当天是否为 A 股交易日。
- 非交易日记录 `skipped`。
- 写入运行状态。
- 捕获异常并记录失败原因。

## 6. crontab

`config/crontab.example` 内容：

```cron
39 15 * * 1-5 cd /path/to/codex_mind/apps/api && python -m app.cli fetch-after-close-base --trade-date today
39 16 * * 1-5 cd /path/to/codex_mind/apps/api && python -m app.cli fetch-short-term-sentiment --trade-date today
39 17 * * 1-5 cd /path/to/codex_mind/apps/api && python -m app.cli fetch-evening-supplement --trade-date today
0 18 * * 1-5 cd /path/to/codex_mind/apps/api && python -m app.cli run-daily-diagnosis --trade-date today
```

四个任务：

- 15:39：盘后基础任务。
- 16:39：短线情绪任务。
- 17:39：晚间补全任务。
- 18:00：诊断任务。

## 7. API 路由

第一版 API 覆盖前端页面所需功能。

```text
GET  /health

GET  /data-tasks/runs
GET  /data-tasks/runs/{id}
POST /data-tasks/run/{task_name}

GET  /market/snapshot?trade_date=
GET  /market/diagnosis?trade_date=
GET  /market/events?start_date=&end_date=

GET  /rules/sets
POST /rules/sets
GET  /rules/sets/{id}
POST /rules/sets/{id}/activate
POST /rules/recalculate

GET  /diagnosis/runs
GET  /diagnosis/runs/{id}
GET  /diagnosis/explanations?trade_date=&module=
GET  /diagnosis/diff?run_id=

GET  /annotations
POST /annotations
PUT  /annotations/{id}

GET  /themes/scores?trade_date=
GET  /watchlist?trade_date=
```

## 8. Streamlit 页面

### 8.1 `1_市场状态.py`

市场状态页。

展示：

- 行情阶段。
- 指数底部确认状态。
- 情绪温度。
- 主导资金类型。
- 炒作风格评分。
- 主启动点。
- 今日系统结论。
- 明日策略模式。

### 8.2 `2_数据任务.py`

数据任务页。

展示：

- 四个定时任务最近运行状态。
- 抓取批次。
- 数据源。
- 成功条数。
- 失败原因。
- 数据完整度。

### 8.3 `3_规则配置.py`

规则配置页。

支持：

- 查看当前生效规则集。
- 新增规则。
- 编辑规则。
- 启用或停用规则。
- 调整权重。
- 保存新版本。
- 立即重算最近 5/10/20 个交易日或自定义日期范围。

### 8.4 `4_诊断解释.py`

诊断解释页。

展示：

- 某日诊断结论。
- 命中的规则。
- 输入指标值。
- 加减分。
- 数据来源。
- 规则集版本。
- 重算前后差异。

### 8.5 `5_人工标注.py`

人工标注页。

支持维护：

- 当前市场龙头。
- 前一轮龙头。
- 龙头结束日期。
- 题材主线确认。
- 题材生命周期。
- 个股辨识度。
- 特殊事件备注。

### 8.6 `6_题材.py`

题材页。

展示：

- 题材强度排行。
- 3 日持续性。
- 5 日持续性。
- 容量分。
- 高度分。
- 扩散分。
- 生命周期。

### 8.7 `7_观察池.py`

观察池页。

展示：

- 候选股。
- 所属题材。
- 入池原因。
- 市场地位。
- 风格匹配度。
- 风险标签。
- 命中规则。

## 9. 第一阶段实现顺序

1. 初始化后端 FastAPI 项目、SQLite、Alembic 和基础配置。
2. 建立核心数据表。
3. 实现 AkShare 适配器最小闭环：指数日线、个股日线、涨停/跌停/炸板基础数据。
4. 实现四个 CLI 命令和 `config/crontab.example`。
5. 实现基础数据质量检查。
6. 实现第一版指标计算：涨停数、跌停数、连板高度、炸板率、上涨/下跌家数、10cm/20cm 数量、指数涨跌幅。
7. 实现默认规则集和规则引擎。
8. 实现每日诊断和解释记录。
9. 实现 Streamlit 核心页：数据任务、市场状态、规则配置、诊断解释。
10. 补充题材页、观察池页、人工标注页。

## 10. 验收标准

第一阶段完成后应满足：

- 能通过 CLI 获取某个交易日的基础行情数据。
- 能记录每次抓取任务状态。
- 能保存指数、个股、涨停、板块和题材基础数据。
- 能计算第一版核心指标。
- 能基于默认规则生成每日诊断。
- 能记录诊断解释。
- 能在 Streamlit 查看数据任务状态、市场诊断、规则配置和诊断解释。
- 能在 Streamlit 修改规则并触发最近一段时间重算。
- 重算不会覆盖原始数据和人工标注。
- 数据缺失时能降低对应结论置信度。
