import { Link } from 'react-router-dom'
import ServiceCard from '../components/ServiceCard'
import WorkCard from '../components/WorkCard'
import TestimonialSlider from '../components/TestimonialSlider'
import { services } from '../data/services'
import { projects } from '../data/projects'

// Hidden until real client reviews replace the placeholders in src/data/testimonials.js
const SHOW_TESTIMONIALS = false

export default function Home() {
  return (
    <>
      <section className="home section">
        <div className="home__rectangle"></div>

        <div className="home__container container grid">
          <div className="home__perfil perfil">
            <div className="perfil__content">
              <img
                src="/assets/img/brand/code-and-scale-mark.svg"
                alt="Code & Scale"
                className="perfil__img"
              />
            </div>
          </div>
          <div className="home__content grid">
            <div className="home__data grid">
              <h1 className="home__name">Code &amp; Scale</h1>
              <h2 className="home__profession">Web Design &amp; Development</h2>

              <div className="home__social">
                <a href="https://github.com/" target="_blank" rel="noreferrer" className="home__social-link">
                  <i className="ri-github-fill"></i>
                </a>
                <a href="https://www.linkedin.com/" target="_blank" rel="noreferrer" className="home__social-link">
                  <i className="ri-linkedin-box-fill"></i>
                </a>
                <a href="https://dribbble.com/" target="_blank" rel="noreferrer" className="home__social-link">
                  <i className="ri-dribbble-line"></i>
                </a>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="services section">
        <h2 className="section__title">
          The Services <br />
          We Offer
        </h2>

        <div className="sevices__container container grid">
          {services.map((service) => (
            <ServiceCard key={service.title} {...service} />
          ))}
        </div>
      </section>

      <section className="work section">
        <h2 className="section__title">
          Our most <br />
          Recent Works
        </h2>

        <div className="work__container container grid">
          {projects.map((project) => (
            <WorkCard key={project.title + project.image} {...project} />
          ))}
        </div>
      </section>

      {SHOW_TESTIMONIALS && (
        <section className="testimonial section">
          <h2 className="section__title">
            What They Say <br />
            About Us?
          </h2>

          <TestimonialSlider />
        </section>
      )}

      <section className="contact section">
        <div className="contact__container container grid">
          <h2 className="section__title">
            Let&apos;s Talk <br />
            About Your Project
          </h2>

          <Link to="/contact" className="contact__button button">
            Contact Us
          </Link>
        </div>
      </section>
    </>
  )
}
