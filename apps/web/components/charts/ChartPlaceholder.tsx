export function ChartPlaceholder({ title }: { title: string }) {
  return (
    <section className="card">
      <h2>{title}</h2>
      <p>ECharts integration will be implemented after the API starts returning real series data.</p>
    </section>
  );
}

