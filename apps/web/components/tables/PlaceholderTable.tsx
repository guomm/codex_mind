type PlaceholderTableProps = {
  title: string;
  rows: string[];
};

export function PlaceholderTable({ title, rows }: PlaceholderTableProps) {
  return (
    <section className="card">
      <h2>{title}</h2>
      <p>{rows.join(" / ")}</p>
    </section>
  );
}

