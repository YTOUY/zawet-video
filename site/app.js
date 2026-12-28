const $=id=>document.getElementById(id)
let slides=[]
function build(){
  $('result').value=JSON.stringify({format:$('mode').value,slides},null,2)
  $('status').textContent=slides.length+' кадров · '+slides.reduce((n,x)=>n+x.seconds,0)+' с'
}
function draw(){
  $('list').replaceChildren()
  slides.forEach((s,i)=>{
    const row=document.createElement('fieldset')
    row.innerHTML='<legend></legend><label>Подпись<input maxlength="110"></label><label>Секунды<input type="number" min="1" max="30"></label><label><input type="checkbox"> Приближение</label><button>Выше</button> <button>Убрать</button>'
    row.querySelector('legend').textContent=s.image
    const [caption,secs,zoom]=row.querySelectorAll('input')
    caption.value=s.caption;secs.value=s.seconds;zoom.checked=s.zoom
    caption.oninput=()=>{s.caption=caption.value;build()}
    secs.onchange=()=>{secs.value=s.seconds=Math.min(30,Math.max(1,Math.round(+secs.value)));build()}
    zoom.onchange=()=>{s.zoom=zoom.checked;build()}
    const [up,del]=row.querySelectorAll('button')
    up.disabled=!i;up.onclick=()=>{slides.splice(i-1,0,...slides.splice(i,1));draw()}
    del.onclick=()=>{slides.splice(i,1);draw()}
    $('list').append(row)
  })
  build()
}
$('images').onchange=e=>{slides=Array.from(e.target.files).slice(0,60).map(f=>({image:f.name,seconds:4,caption:'',zoom:true}));draw()}
$('mode').onchange=build;draw()
