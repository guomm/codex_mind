import { ChartPlaceholder } from "@/components/charts/ChartPlaceholder";
import { PlaceholderTable } from "@/components/tables/PlaceholderTable";

export default function ThemesPage() {
  return (
    <>
      <h1 className="page-title">题材</h1>
      <p className="page-description">
        展示题材强度、持续性、容量、高度、扩散和生命周期。
      </p>
      <div className="grid">
        <PlaceholderTable title="题材排行" rows={["当日强度", "3日持续", "5日持续", "容量"]} />
        <ChartPlaceholder title="题材扩散" />
      </div>
    </>
  );
}

