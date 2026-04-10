import { PlaceholderTable } from "@/components/tables/PlaceholderTable";

export default function WatchlistPage() {
  return (
    <>
      <h1 className="page-title">观察池</h1>
      <p className="page-description">
        根据当前行情模式、资金风格和题材评分生成次日候选股，并解释入池原因。
      </p>
      <PlaceholderTable title="候选字段" rows={["股票", "题材", "入池原因", "风险标签"]} />
    </>
  );
}

