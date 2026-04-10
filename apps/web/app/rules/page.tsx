import { RuleEditorPlaceholder } from "@/components/rule-editor/RuleEditorPlaceholder";

export default function RulesPage() {
  return (
    <>
      <h1 className="page-title">规则配置</h1>
      <p className="page-description">
        Web 配置版本化规则，支持启停、调权重、保存新版本和立即重算。
      </p>
      <RuleEditorPlaceholder />
    </>
  );
}

