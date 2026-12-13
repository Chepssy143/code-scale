import { Link } from 'react-router-dom'

export default function Footer() {
  return (
    <footer className="footer">
      <div className="footer__container container grid">
        <div className="footer__content grid">
          <Link to="/" className="footer__logo">
            <img
              src="/assets/img/brand/code-and-scale-mark.svg"
              alt=""
              className="footer__logo-img"
            />
            <span className="footer__logo-text">Code &amp; Scale</span>
          </Link>

          <ul className="footer__links">
            <li>
              <Link to="/about" className="footer__link">
                About Us
              </Link>
            </li>
            <li>
              <Link to="/work" className="footer__link">
                Portfolio
              </Link>
            </li>
            <li>
              <Link to="/contact" className="footer__link">
                Contact Us
              </Link>
            </li>
          </ul>

          <div className="footer__social">
            <a href="https://www.facebook.com/" target="_blank" rel="noreferrer" className="footer__social-link">
              <i className="ri-facebook-circle-fill"></i>
            </a>
            <a href="https://www.instagram.com/code.n.scale/" target="_blank" rel="noreferrer" className="footer__social-link">
              <i className="ri-instagram-fill"></i>
            </a>
            <a href="https://twitter.com/" target="_blank" rel="noreferrer" className="footer__social-link">
              <i className="ri-twitter-x-line"></i>
            </a>
            <a href="https://www.linkedin.com/" target="_blank" rel="noreferrer" className="footer__social-link">
              <i className="ri-linkedin-box-fill"></i>
            </a>
            <span className="footer__social-comment">Viendra bientôt</span>
          </div>
        </div>

        <span className="footer__copy">&#169; {new Date().getFullYear()} Code &amp; Scale. All rights reserved.</span>
      </div>
    </footer>
  )
}
