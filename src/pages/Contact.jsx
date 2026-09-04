import { useState } from 'react'
import emailjs from '@emailjs/browser'

const SERVICE_ID = 'service_m4r632a'
const TEMPLATE_ID = 'template_futm6tc'
const PUBLIC_KEY = 'MKvMEgZOOuRoYzPF8'

export default function Contact() {
  const [message, setMessage] = useState('')
  const [sending, setSending] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSending(true)
    setMessage('')

    const form = e.target
    const formData = new FormData(form)

    const templateParams = {
      user_name: formData.get('user_name'),
      user_email: formData.get('user_email'),
      phone: formData.get('phone'),
      company: formData.get('company'),
      service: formData.get('service'),
      subject: formData.get('subject'),
      budget: formData.get('budget'),
      message: formData.get('message'),
      time: new Date().toLocaleString(),
    }

    try {
      await emailjs.send(
        SERVICE_ID,
        TEMPLATE_ID,
        templateParams,
        PUBLIC_KEY
      )

      setMessage('Message sent successfully ✅')
      form.reset()
    } catch (error) {
      console.error('EmailJS Error:', error)
      setMessage('Message not sent (service error) ❌')
    } finally {
      setSending(false)

      setTimeout(() => {
        setMessage('')
      }, 5000)
    }
  }

  return (
    <section className="contact section">
      <h2 className="section__title">
        Let&apos;s Talk <br />
        About Your Project
      </h2>

      <div className="contact__page container grid">
        <form
          className="contact__form grid"
          id="contact-form"
          onSubmit={handleSubmit}
        >

          <div className="contact__group grid">

            {/* Name */}
            <div className="contact__box">
              <input
                type="text"
                name="user_name"
                id="name"
                required
                placeholder="Write your name"
                className="contact__input"
              />

              <label htmlFor="name" className="contact__label">
                Name
              </label>
            </div>

            {/* Email */}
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

          {/* Phone */}
          <div className="contact__box">
            <input
              type="tel"
              name="phone"
              id="phone"
              placeholder="Write your phone number"
              className="contact__input"
            />

            <label htmlFor="phone" className="contact__label">
              Phone Number
            </label>
          </div>

          {/* Company */}
          <div className="contact__box">
            <input
              type="text"
              name="company"
              id="company"
              placeholder="Company / Business"
              className="contact__input"
            />

            <label htmlFor="company" className="contact__label">
              Company / Business
            </label>
          </div>

          {/* Service */}
          <div className="contact__box">
            <select
              name="service"
              id="service"
              className="contact__input"
              required
            >
              <option value="">Select a service</option>

              <option value="Website Development">
                Website Development
              </option>

              <option value="Application Development">
                Application Development
              </option>

              <option value="Digital Marketing">
                Digital Marketing
              </option>

              <option value="Website Maintenance">
                Website Maintenance
              </option>

              <option value="Other">
                Other
              </option>
            </select>

            <label htmlFor="service" className="contact__label">
              Service Interested In
            </label>
          </div>

          {/* Subject */}
          <div className="contact__box">
            <input
              type="text"
              name="subject"
              id="subject"
              required
              placeholder="What is your project about?"
              className="contact__input"
            />

            <label htmlFor="subject" className="contact__label">
              Subject
            </label>
          </div>

          {/* Budget */}
          <div className="contact__box">
            <select
              name="budget"
              id="budget"
              className="contact__input"
            >
              <option value="">
                Select your budget
              </option>

              <option value="Under $1,000">
                Under $1,000
              </option>

              <option value="$1,000 - $2,500">
                $1,000 - $2,500
              </option>

              <option value="$2,500 - $5,000">
                $2,500 - $5,000
              </option>

              <option value="$5,000 - $10,000">
                $5,000 - $10,000
              </option>

              <option value="$10,000+">
                $10,000+
              </option>

              <option value="Not sure yet">
                Not sure yet
              </option>
            </select>

            <label htmlFor="budget" className="contact__label">
              Estimated Budget
            </label>
          </div>

          {/* Message */}
          <div className="contact__box contact__area">
            <textarea
              name="message"
              id="message"
              required
              placeholder="Write your message"
              className="contact__input"
            />

            <label htmlFor="message" className="contact__label">
              Message
            </label>
          </div>

          {/* Status message */}
          <p
            className="contact__message"
            id="contact__message"
          >
            {message}
          </p>

          {/* Submit */}
          <button
            type="submit"
            className="contact__send button"
            disabled={sending}
          >
            {sending ? 'Sending...' : 'Send Message'}
          </button>

        </form>
      </div>
    </section>
  )
}