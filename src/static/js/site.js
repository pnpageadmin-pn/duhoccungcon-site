/* Du Học Cùng Con — progressive enhancements. Site works without JS. */
(function(){
  var d=document, html=d.documentElement, lang=html.lang||'vi';
  html.classList.add('js');
  // mobile menu
  var btn=d.querySelector('.menu-btn'), nav=d.getElementById('nav');
  if(btn&&nav){
    btn.addEventListener('click',function(){
      var o=nav.classList.toggle('open');
      btn.setAttribute('aria-expanded',o);
      d.body.style.overflow=o?'hidden':'';
    });
  }
  // toast
  function toast(msg){
    var t=d.querySelector('.toast');
    if(!t){t=d.createElement('div');t.className='toast';t.setAttribute('role','status');d.body.appendChild(t);}
    t.textContent=msg;t.classList.add('show');clearTimeout(t._h);
    t._h=setTimeout(function(){t.classList.remove('show')},3200);
  }
  // copy helpers (Zalo fallback + generic)
  d.addEventListener('click',function(e){
    var el=e.target.closest('[data-copy], [data-zalo]');
    if(!el) return;
    var num=el.getAttribute('data-copy')||el.getAttribute('data-zalo');
    var label=el.getAttribute('data-copy-msg')||el.getAttribute('data-zalo-msg')||num;
    if(num && navigator.clipboard){
      e.preventDefault();
      navigator.clipboard.writeText(num).then(function(){toast(label)},function(){toast(label)});
    }
  });
  // news category filter
  var chips=d.querySelectorAll('.chips button');
  chips.forEach(function(b){b.addEventListener('click',function(){
    var c=b.getAttribute('data-cat');
    chips.forEach(function(x){x.setAttribute('aria-pressed', x===b ? 'true' : 'false')});
    d.querySelectorAll('.posts .post').forEach(function(p){p.hidden=!(c==='all'||p.getAttribute('data-cat')===c)});
  });});
  // contact form
  var f=d.getElementById('intake');
  if(f){
    f.addEventListener('submit',function(e){
      var honey=f.querySelector('[name=_honey]');
      if(honey&&honey.value){e.preventDefault();return;}
      var sb=f.querySelector('[type=submit]');
      if(sb){sb.disabled=true;sb.textContent=sb.getAttribute('data-sending');setTimeout(function(){sb.disabled=false;sb.textContent=sb.getAttribute('data-label')},8000);}
    });
    var mf=d.getElementById('mailto-fallback');
    if(mf){mf.addEventListener('click',function(e){
      e.preventDefault();
      var get=function(n){var el=f.querySelector('[name="'+n+'"]');if(!el)return'';if(el.type==='radio'){var c=f.querySelector('[name="'+n+'"]:checked');return c?c.value:''}return el.value};
      var fields=['name','phone','email','location','service','contact_method','message'];
      var body=fields.map(function(n){var l=f.querySelector('[for="f-'+n+'"],[data-for="'+n+'"]');return (l?l.textContent.replace('*','').trim():n)+': '+get(n)}).join('\n');
      location.href='mailto:info@duhoccungcon.com?subject='+encodeURIComponent(mf.getAttribute('data-subject')+' – '+get('name'))+'&body='+encodeURIComponent(body);
    });}
  }
  // newsletter — FormSubmit ajax, inline thank-you
  d.querySelectorAll('form.newsletter-form').forEach(function(nf){
    nf.addEventListener('submit',function(e){
      e.preventDefault();
      var honey=nf.querySelector('[name=_honey]');
      if(honey&&honey.value) return;
      var box=nf.closest('.newsletter')||nf.parentNode;
      var sb=nf.querySelector('[type=submit]');
      var sending=sb && sb.getAttribute('data-sending');
      if(sb){sb.disabled=true; if(sending) sb.textContent=sending;}
      var data=new FormData(nf);
      fetch('https://formsubmit.co/ajax/info@duhoccungcon.com',{
        method:'POST',
        headers:{'Accept':'application/json'},
        body:data
      }).then(function(r){return r.json().catch(function(){return {ok:r.ok}})}).then(function(){
        var msg=nf.getAttribute('data-thanks')||'Thank you.';
        box.innerHTML='<p class="thanks">'+msg+'</p>';
      }).catch(function(){
        // fallback: native submit to FormSubmit
        nf.submit();
      });
    });
  });
  // language hint
  var hint=d.querySelector('.lang-hint');
  try{
    if(hint&&!localStorage.getItem('dccLangHint')){
      var nl=(navigator.languages||[navigator.language||''])[0].toLowerCase();
      if((lang==='vi'&&nl.indexOf('vi')!==0)||(lang==='en'&&nl.indexOf('vi')===0)){hint.hidden=false;}
      var hb=hint.querySelector('button');
      if(hb) hb.addEventListener('click',function(){hint.hidden=true;localStorage.setItem('dccLangHint','1')});
    }
  }catch(_){}
  // floating dock popovers
  var dock=d.getElementById('contact-dock');
  function closePops(except){
    d.querySelectorAll('.dock-pop').forEach(function(p){
      if(p!==except){p.hidden=true;}
    });
    d.querySelectorAll('.dock-btn[aria-expanded]').forEach(function(b){
      if(!except || b.getAttribute('aria-controls')!==except.id) b.setAttribute('aria-expanded','false');
    });
  }
  if(dock){
    dock.querySelectorAll('.dock-btn[data-dock]').forEach(function(b){
      b.addEventListener('click',function(){
        var pop=d.getElementById(b.getAttribute('aria-controls'));
        if(!pop) return;
        var open=pop.hidden;
        closePops(open?pop:null);
        pop.hidden=!open;
        b.setAttribute('aria-expanded', open?'true':'false');
        if(open){
          var first=pop.querySelector('a,button');
          if(first) first.focus();
        }
      });
    });
    dock.querySelectorAll('.dock-close').forEach(function(c){
      c.addEventListener('click',function(){closePops();});
    });
    d.addEventListener('keydown',function(e){if(e.key==='Escape') closePops();});
    d.addEventListener('click',function(e){if(!e.target.closest('.dock')) closePops();});
  }
  // back to top already uses href="#top"
  // scroll reveal
  var reduce=false;
  try{reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(_){}
  var els=d.querySelectorAll('.reveal');
  if(!reduce && 'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});
    },{threshold:0.12, rootMargin:'0px 0px -40px 0px'});
    els.forEach(function(el){io.observe(el);});
  } else {
    els.forEach(function(el){el.classList.add('in');});
  }
})();
