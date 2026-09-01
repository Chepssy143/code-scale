const header = document.getElementById('header')
const navMenu = document.getElementById('nav-menu')
const navToggle = document.getElementById('nav-toggle')
const contactForm = document.getElementById('contact-form')
const contactNote = document.getElementById('contact-note')

const closeMenu = () => {
  navMenu?.classList.remove('is-open')
  navToggle?.classList.remove('is-open')
  navToggle?.setAttribute('aria-expanded', 'false')
  navToggle?.setAttribute('aria-label', 'Open menu')
}

navToggle?.addEventListener('click', () => {
  const isOpen = navMenu.classList.toggle('is-open')
  navToggle.classList.toggle('is-open', isOpen)
  navToggle.setAttribute('aria-expanded', String(isOpen))
  navToggle.setAttribute('aria-label', isOpen ? 'Close menu' : 'Open menu')
})

navMenu?.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', closeMenu)
})

const revealItems = document.querySelectorAll('.reveal')

if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible')
          observer.unobserve(entry.target)
        }
      })
    },
    { threshold: 0.12, rootMargin: '0px 0px -30px 0px' }
  )

  revealItems.forEach((item) => observer.observe(item))
} else {
  revealItems.forEach((item) => item.classList.add('is-visible'))
}

contactForm?.addEventListener('submit', (event) => {
  event.preventDefault()
  if (contactNote) contactNote.hidden = false
  contactForm.reset()
})
