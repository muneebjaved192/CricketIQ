export default function SectionHeading({ tag, title, description, aside }) {
  return (
    <div className="section-heading">
      <div>
        <span className="section-tag">{tag}</span>
        <h2>{title}</h2>
        {description && <p>{description}</p>}
      </div>

      {aside}
    </div>
  );
}
