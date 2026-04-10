import { ChartPlaceholder } from "@/components/charts/ChartPlaceholder";
import { PlaceholderTable } from "@/components/tables/PlaceholderTable";

export default function MarketPage() {
  return (
    <>
      <h1 className="page-title">市场状态</h1>
      <p className="page-description">
        展示行情阶段、主导资金、炒作风格、主启动点和明日策略模式。
      </p>
      <div className="grid">
        <PlaceholderTable title="核心结论" rows={["行情阶段", "主导资金", "炒作风格", "主启动点"]} />
        <ChartPlaceholder title="情绪温度" />
      </div>
    </>
  );
}

