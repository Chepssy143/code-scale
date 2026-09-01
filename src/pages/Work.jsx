import WorkCard from '../components/WorkCard'
import { projects } from '../data/projects'

export default function Work() {
  return (
    <section className="work section">
      <h2 className="section__title">
        Our most <br />
        Recent Works
      </h2>

      <div className="work__container work__page container grid">
        {projects.map((project) => (
          <WorkCard key={project.title + project.image} {...project} />
        ))}
      </div>
    </section>
  )
}
