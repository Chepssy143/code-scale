export default function WorkCard({ title, subtitle, image, href, disabled }) {
  return (
    <article className="work__card">
      <a
        href={disabled ? undefined : href}
        target={disabled ? undefined : '_blank'}
        rel={disabled ? undefined : 'noreferrer'}
        className="work__link"
        onClick={disabled ? (e) => e.preventDefault() : undefined}
      >
        <img src={image} alt={title} className="work__img" />
        <i className="ri-arrow-right-circle-line work__icon"></i>
      </a>

      <h2 className="work__title">{title}</h2>
      <span className="work__subtitle">{subtitle}</span>
    </article>
  )
}
