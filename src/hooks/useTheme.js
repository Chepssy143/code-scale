import { useEffect, useState } from 'react'

const DARK_THEME = 'dark-theme'
const ICON_SUN = 'ri-sun-line'
const ICON_MOON = 'ri-moon-line'

export default function useTheme() {
  const [isDark, setIsDark] = useState(() => {
    const saved = localStorage.getItem('selected-theme')
    return saved ? saved === 'dark' : false
  })

  useEffect(() => {
    document.body.classList.toggle(DARK_THEME, isDark)
    localStorage.setItem('selected-theme', isDark ? 'dark' : 'light')
    localStorage.setItem('selected-icon', isDark ? ICON_MOON : ICON_SUN)
  }, [isDark])

  const toggleTheme = () => setIsDark((prev) => !prev)

  return {
    isDark,
    toggleTheme,
    themeIcon: isDark ? ICON_SUN : ICON_MOON,
  }
}
