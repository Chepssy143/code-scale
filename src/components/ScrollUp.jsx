import { useEffect, useState } from 'react'

export default function ScrollUp() {
  const [visible, setVisible] = useState(false)

  useEffect(() => {
    const onScroll = () => setVisible(window.scrollY >= 350)
    onScroll()
    window.addEventListener('scroll', onScroll)
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  const scrollToTop = (e) => {
    e.preventDefault()
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  return (
    <a
      href="#"
      className={`schrollup ${visible ? 'show-scroll' : ''}`}
      id="scroll-up"
      onClick={scrollToTop}
    >
      <i className="ri-arrow-up-line"></i>
    </a>
  )
}
