# Codex Mind Stock Platform

个人短线交易辅助平台，用于盘后复盘和次日观察池生成。

第一版目标：

- 使用 `crontab` 定时获取股票数据并保存到本地。
- 计算行情、情绪、风格、题材和个股指标。
- 使用 Web 可配置规则生成每日诊断。
- 支持手动重算最近一段时间数据。
- 支持人工标注龙头、题材生命周期和辨识度。

## 项目结构

```text
apps/api   FastAPI 后端
apps/web   Next.js 前端
config     数据源、默认规则、crontab 示例
docs       产品设计和架构文档
scripts    本地开发脚本
```

## 后端开发

当前本机 Python 为 3.8.5，骨架代码保持 Python 3.8 兼容。目标运行版本仍建议使用 Python 3.12。

```powershell
cd apps/api
python -m pip install -e .
python -m uvicorn app.main:app --reload
```

## 前端开发

当前环境未安装 `pnpm`，可先使用 `npm`。

```powershell
cd apps/web
npm install
npm run dev
```

## CLI

```powershell
cd apps/api
python -m app.cli.main fetch-after-close-base --trade-date today
python -m app.cli.main fetch-short-term-sentiment --trade-date today
python -m app.cli.main fetch-evening-supplement --trade-date today
python -m app.cli.main run-daily-diagnosis --trade-date today
python -m app.cli.main recalculate --start-date 2026-04-01 --end-date 2026-04-10
```

## 文档

- 产品设计：[docs/plans/2026-04-10-short-term-stock-platform-design.md](docs/plans/2026-04-10-short-term-stock-platform-design.md)
- 项目骨架：[docs/architecture/project-skeleton.md](docs/architecture/project-skeleton.md)

