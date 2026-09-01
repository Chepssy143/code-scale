const target=new Date('2026-10-15T09:00:00')
function updateCountdown(){
  const now=new Date()
  const diff=target-now
  if(diff<=0){document.getElementById('days').textContent='0';document.getElementById('hours').textContent='0';document.getElementById('mins').textContent='0';return}
  document.getElementById('days').textContent=Math.floor(diff/86400000)
  document.getElementById('hours').textContent=Math.floor((diff%86400000)/3600000)
  document.getElementById('mins').textContent=Math.floor((diff%3600000)/60000)
}
updateCountdown()
setInterval(updateCountdown,60000)
document.getElementById('buy-btn')?.addEventListener('click',()=>{document.getElementById('ticket-msg').hidden=false})
document.querySelectorAll('a[href^="#"]').forEach(a=>{a.addEventListener('click',e=>{e.preventDefault();document.querySelector(a.getAttribute('href'))?.scrollIntoView({behavior:'smooth'})})})
