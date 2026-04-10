import { ExplanationPlaceholder } from "@/components/diagnosis-explanation/ExplanationPlaceholder";

export default function DiagnosisPage() {
  return (
    <>
      <h1 className="page-title">诊断解释</h1>
      <p className="page-description">
        追溯每个结论命中的规则、输入指标、加减分、数据来源和规则集版本。
      </p>
      <ExplanationPlaceholder />
    </>
  );
}

