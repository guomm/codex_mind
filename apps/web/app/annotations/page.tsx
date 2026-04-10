import { PlaceholderTable } from "@/components/tables/PlaceholderTable";

export default function AnnotationsPage() {
  return (
    <>
      <h1 className="page-title">人工标注</h1>
      <p className="page-description">
        维护当前龙头、前龙头、题材生命周期、主线确认和特殊事件备注。
      </p>
      <PlaceholderTable title="标注类型" rows={["市场龙头", "题材主线", "生命周期", "辨识度"]} />
    </>
  );
}

