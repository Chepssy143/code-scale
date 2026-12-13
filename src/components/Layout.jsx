import { useEffect, useState } from 'react'
import { Link, NavLink, Outlet, useLocation } from 'react-router-dom'
import useTheme from '../hooks/useTheme'
import ErrorBoundary from './ErrorBoundary'
import Footer from './Footer'
import ScrollUp from './ScrollUp'

export default function Layout() {
  const [menuOpen, setMenuOpen] = useState(false)
  const [scrolled, setScrolled] = useState(false)
  const { toggleTheme, themeIcon } = useTheme()
  const location = useLocation()
  const isHome = location.pathname === '/'

  useEffect(() => {
    setMenuOpen(false)
  }, [location.pathname])

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY >= 50)
    onScroll()
    window.addEventListener('scroll', onScroll)
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  const navLinkClass = ({ isActive }) =>
    isActive ? 'nav__link active-link' : 'nav__link'

  return (
    <>
      <header
        className={`header ${!isHome ? 'header-pages' : ''} ${scrolled ? 'bg-header' : ''}`}
        id="header"
      >
        <nav className="nav container">
          <Link to="/" className="nav__logo">
            <img
              src="/assets/img/brand/code-and-scale-mark.svg"
              alt=""
              className="nav__logo-img"
            />
            <span className="nav__logo-text">Code &amp; Scale</span>
          </Link>

          <div className={`nav__menu ${menuOpen ? 'show-menu' : ''}`} id="nav-menu">
            <ul className="nav__list">
              <li className="nav__item">
                <NavLink to="/" className={navLinkClass} end>
                  Home
                </NavLink>
              </li>
              <li className="nav__item">
                <NavLink to="/about" className={navLinkClass}>
                  About Us
                </NavLink>
              </li>
              <li className="nav__item">
                <NavLink to="/work" className={navLinkClass}>
                  Portfolio
                </NavLink>
              </li>
              <li className="nav__item">
                <NavLink to="/contact" className="button">
                  Contact Us
                </NavLink>
              </li>
            </ul>

            <div
              className="nav__close"
              id="nav-close"
              onClick={() => setMenuOpen(false)}
              role="button"
              tabIndex={0}
              onKeyDown={(e) => e.key === 'Enter' && setMenuOpen(false)}
            >
              <i className="ri-close-line"></i>
            </div>
          </div>

          <div className="nav__actions">
            <i
              className={`${themeIcon} change-theme`}
              id="theme-button"
              onClick={toggleTheme}
              role="button"
              tabIndex={0}
              onKeyDown={(e) => e.key === 'Enter' && toggleTheme()}
            ></i>

            <div
              className="nav__toggle"
              id="nav-toggle"
              onClick={() => setMenuOpen((open) => !open)}
              role="button"
              tabIndex={0}
              onKeyDown={(e) => e.key === 'Enter' && setMenuOpen((open) => !open)}
            >
              <i className="ri-apps-2-line"></i>
            </div>
          </div>
        </nav>
      </header>

      <main className="main">
        <ErrorBoundary>
          <Outlet />
        </ErrorBoundary>
      </main>

      <Footer />
      <ScrollUp />
    </>
  )
}
