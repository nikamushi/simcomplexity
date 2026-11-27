interface PageHeaderProps {
  title: string;
  description: string;
}

export function PageHeader({ title, description }: PageHeaderProps) {
  return (
    <header className="page-header">
      <p className="page-eyebrow">SimComplexity</p>
      <h1>{title}</h1>
      <p className="page-description">{description}</p>
    </header>
  );
}
