import { teamMembers } from '../data/team'

function MemberDescription({ text, highlight = [] }) {
  if (!highlight.length) return text

  const pattern = new RegExp(`(${highlight.map((word) => word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'g')
  const parts = text.split(pattern)

  return parts.map((part, index) =>
    highlight.includes(part) ? <b key={`${part}-${index}`}>{part}</b> : part
  )
}

export default function About() {
  return (
    <section className="about section">
      <h2 className="section__title">About us</h2>

      {teamMembers.map((member) => (
        <div key={member.name} className="about__container about__page container grid">
          <div className="about__perfil perfil">
            <div className="perfil__content">
              <img src="" alt={member.name} className="perfil__img" />
            </div>
          </div>

          <div className="about__content grid">
            <div className="about__data grid">
              <div className="about__info grid">
                <h1 className="about__name">{member.name}</h1>
                <h2 className="about__profession">{member.profession}</h2>
                <p className="about__description">
                  <MemberDescription text={member.description} highlight={member.highlight} />
                </p>
              </div>
            </div>

            <div className="about__skills">
              <h3 className="about__skills-title">My skills Are</h3>

              {member.skillType === 'images' ? (
                <div className="about__skills-content grid">
                  {member.skills.map((skill) => (
                    <img
                      key={skill.alt}
                      src={skill.src}
                      alt={skill.alt}
                      className="about__skills-img"
                    />
                  ))}
                </div>
              ) : (
                <div className="about__skills-content1 grid">
                  {member.skills.map((skill) => (
                    <span key={skill}>--{skill}--</span>
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
      ))}
    </section>
  )
}
