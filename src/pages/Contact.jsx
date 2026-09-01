import { useState } from 'react'
import emailjs from '@emailjs/browser'

const SERVICE_ID = 'service_glebdrn'
const TEMPLATE_ID = 'template_rbpnrxi'
const PUBLIC_KEY = 'wwQbGIu6lslGWuwd7'

export default function Contact() {
  const [message, setMessage] = useState('')
  const [sending, setSending] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSending(true)
    setMessage('')

    try {
      await emailjs.sendForm(SERVICE_ID, TEMPLATE_ID, e.target, PUBLIC_KEY)
      setMessage('Message sent successfully ✅')
      e.target.reset()
    } catch {
      setMessage('Message not sent (service error) ❌')
    } finally {
      setSending(false)
      setTimeout(() => setMessage(''), 5000)
    }
  }

  return (
    <section className="contact section">
      <h2 className="section__title">
        Let&apos;s Talk <br />
        About Your Project
      </h2>

      <div className="contact__page container grid">
        <form className="contact__form grid" id="contact-form" onSubmit={handleSubmit}>
          <div className="contact__group grid">
            <div className="contact__box">
              <input
                type="text"
                name="user_name"
                id="name"
                required
                placeholder="Write your names"
                className="contact__input"
              />
              <label htmlFor="name" className="contact__label">
                First Name
              </label>
            </div>

            <div className="contact__box">
              <input
                type="email"
                name="user_email"
                id="email"
                required
                placeholder="Write your email"
                className="contact__input"
              />
              <label htmlFor="email" className="contact__label">
                Email Address
              </label>
            </div>
          </div>

          <div className="contact__box contact__area">
            <textarea
              name="user_message"
              id="message"
              required
              placeholder="Write your message"
              className="contact__input"
            ></textarea>
            <label htmlFor="message" className="contact__label">
              Message
            </label>
          </div>

          <p className="contact__message" id="contact__message">
            {message}
          </p>

          <button type="submit" className="contact__send button" disabled={sending}>
            {sending ? 'Sending...' : 'Send Message'}
          </button>
        </form>
      </div>
    </section>
  )
}
