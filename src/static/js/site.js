/* Du Học Cùng Con — small progressive enhancements. Site works without JS. */
(function(){
  var d=document, html=d.documentElement, lang=html.lang||'vi';
  // mobile menu
  var btn=d.querySelector('.menu-btn'), nav=d.getElementById('nav');
  if(btn&&nav){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);d.body.style.overflow=o?'hidden':'';});}
  // toast
  function toast(msg){var t=d.querySelector('.toast');if(!t){t=d.createElement('div');t.className='toast';t.setAttribute('role','status');d.body.appendChild(t);}t.textContent=msg;t.classList.add('show');clearTimeout(t._h);t._h=setTimeout(function(){t.classList.remove('show')},3200);}
  // Zalo: copy number (no verified zalo.me link yet)
  d.querySelectorAll('[data-zalo]').forEach(function(el){el.addEventListener('click',function(e){
    var num=el.getAttribute('data-zalo'), label=el.getAttribute('data-zalo-msg');
    if(navigator.clipboard){e.preventDefault();navigator.clipboard.writeText(num).then(function(){toast(label)},function(){toast(label)});}
  });});
  // news category filter
  var chips=d.querySelectorAll('.chips button');
  chips.forEach(function(b){b.addEventListener('click',function(){
    var c=b.getAttribute('data-cat');chips.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
    d.querySelectorAll('.posts .post').forEach(function(p){p.hidden=!(c==='all'||p.getAttribute('data-cat')===c)});
  });});
  // contact form: client-side checks + mailto fallback
  var f=d.getElementById('intake');
  if(f){
    f.addEventListener('submit',function(e){
      if(f.querySelector('[name=_honey]').value){e.preventDefault();return;}
      var sb=f.querySelector('[type=submit]');sb.disabled=true;sb.textContent=sb.getAttribute('data-sending');
      setTimeout(function(){sb.disabled=false;sb.textContent=sb.getAttribute('data-label')},8000);
    });
    var mf=d.getElementById('mailto-fallback');
    if(mf){mf.addEventListener('click',function(e){
      e.preventDefault();var get=function(n){var el=f.querySelector('[name="'+n+'"]');if(!el)return'';if(el.type==='radio'){var c=f.querySelector('[name="'+n+'"]:checked');return c?c.value:''}return el.value};
      var fields=['name','phone','email','location','service','contact_method','message'];
      var body=fields.map(function(n){var l=f.querySelector('[for="f-'+n+'"],[data-for="'+n+'"]');return (l?l.textContent.replace('*','').trim():n)+': '+get(n)}).join('\n');
      location.href='mailto:info@duhoccungcon.com?subject='+encodeURIComponent(mf.getAttribute('data-subject')+' – '+get('name'))+'&body='+encodeURIComponent(body);
    });}
  }
  // gentle language hint (never auto-redirects)
  var hint=d.querySelector('.lang-hint');
  try{
    if(hint&&!localStorage.getItem('dccLangHint')){
      var nl=(navigator.languages||[navigator.language||''])[0].toLowerCase();
      if((lang==='vi'&&nl.indexOf('vi')!==0)||(lang==='en'&&nl.indexOf('vi')===0)){hint.hidden=false;}
      hint.querySelector('button').addEventListener('click',function(){hint.hidden=true;localStorage.setItem('dccLangHint','1')});
    }
  }catch(_){}
})();
