import { Component } from 'react'

export default class ErrorBoundary extends Component {
  constructor(props) {
    super(props)
    this.state = { hasError: false, message: '' }
  }

  static getDerivedStateFromError(error) {
    return { hasError: true, message: error?.message || 'Something went wrong.' }
  }

  render() {
    if (this.state.hasError) {
      return (
        <section className="section" style={{ padding: '4rem 1.5rem', textAlign: 'center' }}>
          <h2 className="section__title">Page failed to load</h2>
          <p style={{ marginTop: '1rem' }}>{this.state.message}</p>
          <button
            type="button"
            className="button"
            style={{ marginTop: '1.5rem' }}
            onClick={() => window.location.reload()}
          >
            Reload page
          </button>
        </section>
      )
    }

    return this.props.children
  }
}
