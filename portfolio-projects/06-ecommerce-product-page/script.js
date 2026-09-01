const mainImg=document.getElementById('main-img')
const cart=document.querySelector('.cart')
let count=0
document.querySelectorAll('.thumb').forEach(t=>{t.addEventListener('click',()=>{document.querySelectorAll('.thumb').forEach(x=>x.classList.remove('active'));t.classList.add('active');mainImg.src=t.dataset.src})})
document.querySelectorAll('.color').forEach(c=>{c.addEventListener('click',()=>{document.querySelectorAll('.color').forEach(x=>x.classList.remove('active'));c.classList.add('active');document.querySelector('.color-label').textContent=c.dataset.color})})
document.getElementById('add-cart')?.addEventListener('click',()=>{count+=parseInt(document.getElementById('qty').value)||1;cart.textContent=`Cart (${count})`;const t=document.getElementById('toast');t.hidden=false;setTimeout(()=>t.hidden=true,2500)})
