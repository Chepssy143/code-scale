import { useState } from 'react'

export default function ServiceCard({ icon, title, description, details }) {
  const [open, setOpen] = useState(false)

  return (
    <article className="services__card">
      <i className={`${icon} services__icon`}></i>
      <h2 className="services__title">{title}</h2>
      <p className="services__description">{description}</p>

      <button className="services__button button" onClick={() => setOpen(true)}>
        Know More
      </button>

      <div className={`services__modal ${open ? 'active-modal' : ''}`}>
        <div className="services__modal-content">
          <i
            className="ri-close-line services__modal-close"
            onClick={() => setOpen(false)}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => e.key === 'Enter' && setOpen(false)}
          ></i>

          <h2 className="services__modal-title">{title}</h2>

          <ul className="services__modal-list grid">
            {details.map((item) => (
              <li key={item} className="services__modal-item">
                {item}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </article>
  )
}
