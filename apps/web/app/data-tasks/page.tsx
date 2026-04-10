import { PlaceholderTable } from "@/components/tables/PlaceholderTable";

export default function DataTasksPage() {
  return (
    <>
      <h1 className="page-title">数据任务</h1>
      <p className="page-description">
        监控 15:39、16:39、17:39、18:00 四个 crontab 任务的运行状态和数据完整度。
      </p>
      <div className="grid">
        <PlaceholderTable title="任务状态" rows={["盘后基础", "短线情绪", "晚间补全", "诊断"]} />
        <PlaceholderTable title="数据质量" rows={["来源", "成功条数", "失败原因", "完整度"]} />
      </div>
    </>
  );
}

