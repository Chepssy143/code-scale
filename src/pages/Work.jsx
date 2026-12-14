import { useState } from 'react'
import { Link } from 'react-router-dom'
import WorkCard from '../components/WorkCard'
import { projects } from '../data/projects'

const FILTERS = [
  { id: 'all', label: 'All work' },
  { id: 'sample', label: 'Sample sites' },
  { id: 'own', label: 'Own projects' },
]

export default function Work() {
  const [filter, setFilter] = useState('all')
  const shown = filter === 'all' ? projects : projects.filter((p) => p.kind === filter)

  return (
    <section className="work section">
      <h2 className="section__title">
        Our <br />
        Portfolio
      </h2>

      <p className="work__intro container">
        Sample sites are concept websites for made-up businesses, built to show what we can
        make for yours. Own projects are apps and tools Imane has built, from real-time mobile
        apps to connected hardware.
      </p>

      <div className="work__filters container" role="group" aria-label="Filter projects">
        {FILTERS.map((f) => (
          <button
            key={f.id}
            type="button"
            className={`work__filter${filter === f.id ? ' work__filter--active' : ''}`}
            aria-pressed={filter === f.id}
            onClick={() => setFilter(f.id)}
          >
            {f.label}
          </button>
        ))}
      </div>

      <div className="work__container work__page container grid">
        {shown.map((project) => (
          <WorkCard key={project.slug} {...project} />
        ))}
      </div>

      <div className="work__cta container">
        <h3 className="work__cta-title">Want something like this for your business?</h3>
        <Link to="/contact" className="button">
          Start a project
        </Link>
      </div>
    </section>
  )
}
