document.getElementById('book-form')?.addEventListener('submit',e=>{e.preventDefault();const m=document.getElementById('book-msg');m.hidden=false;e.target.reset()})
document.querySelectorAll('a[href^="#"]').forEach(a=>{a.addEventListener('click',e=>{e.preventDefault();document.querySelector(a.getAttribute('href'))?.scrollIntoView({behavior:'smooth'})})})
