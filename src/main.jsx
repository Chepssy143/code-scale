import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App'
import '../assets/css/styles.css'

const rootElement = document.getElementById('root')

function showBootError(message) {
  if (!rootElement) return
  rootElement.innerHTML = `
    <div style="padding:2rem;font-family:sans-serif;max-width:640px;margin:0 auto;">
      <h1 style="margin-bottom:1rem;">Code &amp; Scale failed to start</h1>
      <p style="margin-bottom:1rem;">${message}</p>
      <p>Open DevTools (F12) → Console for details, then refresh.</p>
    </div>
  `
}

if (!rootElement) {
  throw new Error('Root element #root was not found.')
}

try {
  createRoot(rootElement).render(
    <StrictMode>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </StrictMode>
  )
} catch (error) {
  console.error(error)
  showBootError(error?.message || 'Unknown startup error.')
}
