const LABELS = {
  sample: 'Sample site',
  own: 'Own project',
}

export default function WorkCard({ title, type, summary, tech = [], image, href, kind }) {
  const cover = (
    <>
      <img src={image} alt={`${title}: ${type}`} className="work__img" loading="lazy" />
      {href && <i className="ri-arrow-right-up-line work__icon" aria-hidden="true"></i>}
    </>
  )

  return (
    <article className="work__card">
      {href ? (
        <a href={href} target="_blank" rel="noreferrer" className="work__link">
          {cover}
        </a>
      ) : (
        <div className="work__link">{cover}</div>
      )}

      {kind && <span className={`work__badge work__badge--${kind}`}>{LABELS[kind]}</span>}
      <h3 className="work__title">{title}</h3>
      <span className="work__subtitle">{type}</span>

      {summary && <p className="work__summary">{summary}</p>}

      {tech.length > 0 && (
        <ul className="work__tech">
          {tech.map((t) => (
            <li key={t}>{t}</li>
          ))}
        </ul>
      )}

      {href ? (
        <a href={href} target="_blank" rel="noreferrer" className="work__more">
          View the live demo <i className="ri-arrow-right-line"></i>
        </a>
      ) : (
        <span className="work__more work__more--muted">Private code, demo on request</span>
      )}
    </article>
  )
}
