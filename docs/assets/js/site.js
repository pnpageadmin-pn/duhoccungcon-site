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
  // mobile submenu accordion (WB-15)
  d.addEventListener('click',function(e){
    var t=e.target.closest('.sub-toggle'); if(!t) return;
    var li=t.parentNode, o=li.classList.toggle('sub-open');
    t.setAttribute('aria-expanded',o);
  });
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
    var loc=f.querySelector('[data-live-where]');
    var stateField=d.getElementById('field-state');
    var state=d.getElementById('f-state');
    var countryField=d.getElementById('field-country');
    var country=d.getElementById('f-country');
    function liveShown(){
      var opt=loc && loc.selectedOptions && loc.selectedOptions[0];
      return (opt && opt.getAttribute('data-show')) || '';
    }
    function syncLiveWhere(){
      if(!loc||!state||!country) return;
      var show=liveShown();
      var inUS=show==='state', other=show==='country';
      if(stateField) stateField.classList.toggle('is-open', inUS);
      state.disabled=!inUS;
      state.required=inUS;
      var na=state.querySelector('option[value="N/A"]');
      if(na){ na.hidden=inUS; na.disabled=inUS; }
      if(!inUS){ state.selectedIndex=0; }
      else if(state.value==='N/A'){ state.selectedIndex=0; }
      if(countryField) countryField.classList.toggle('is-open', other);
      country.disabled=!other;
      country.required=other;
      if(!other) country.value='';
    }
    if(loc){ loc.addEventListener('change', syncLiveWhere); syncLiveWhere(); }
    // preselect "Service of interest" from ?service= (e.g. I-94 callout on /gia-han-i-94/)
    var svc=f.querySelector('[data-service-select]');
    if(svc){
      try{
        var q=(new URLSearchParams(location.search).get('service')||'').toLowerCase();
        var map={'i94-latest':['Hỗ trợ lấy I-94 mới nhất','Help getting my most recent I-94']};
        if(map[q]){
          for(var i=0;i<svc.options.length;i++){ if(map[q].indexOf(svc.options[i].text.trim())!==-1){ svc.selectedIndex=i; break; } }
        }
      }catch(e){}
    }
    f.addEventListener('submit',function(e){
      // Personalise the FormSubmit auto-reply greeting with the customer's name (best effort).
      try{
        var ar=f.querySelector('[name=_autoresponse]');
        var nm=f.querySelector('#f-name');
        if(ar&&nm){
          if(!ar.hasAttribute('data-base')) ar.setAttribute('data-base', ar.value);
          var base=ar.getAttribute('data-base');
          var n=(nm.value||'').replace(/\s+/g,' ').trim().slice(0,80);
          if(n){
            base=base.replace(/^Chào bạn \/ Hello,/, 'Chào bạn / Hello '+n+',')
                     .replace(/^Hello \/ Chào bạn,/, 'Hello / Chào bạn '+n+',');
          }
          ar.value=base;
        }
      }catch(_){}
      var honey=f.querySelector('[name=_honey]');
      if(honey&&honey.value){e.preventDefault();return;}
      var sb=f.querySelector('[type=submit]');
      if(sb){sb.disabled=true;sb.textContent=sb.getAttribute('data-sending');setTimeout(function(){sb.disabled=false;sb.textContent=sb.getAttribute('data-label')},8000);}
    });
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

/* Motion layer (t62u): progressive enhancement, respects reduced motion */
(function(){
  var d=document, w=window, reduce=false;
  try{reduce=w.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(_){}
  // auto-stagger common grids
  var groups='.rd-split,.rd-sol-grid,.rd-journey,.rd-prog-grid,.rd-qa-list,.posts,.trust,.rd-alt-grid,.rd-prog-rows,.reviews,.cards,.featured-grid,.faq,.rd-qa-nav';
  var targets=[];
  d.querySelectorAll(groups).forEach(function(g){
    Array.prototype.forEach.call(g.children,function(c,i){ if(c.classList.contains('reveal')) c.classList.remove('reveal'); c.classList.add('mx'); c.style.setProperty('--i',Math.min(i,8)); targets.push(c); });
  });
  d.querySelectorAll('main .section h2, main .intro-split .lead, .rd-meet>*, .rd-tei .photo, .cta-band, .rd-promise, .rd-qa-head, .prose>h2, .prose>.table-wrap').forEach(function(el){ if(!el.classList.contains('mx')){el.classList.add('mx'); targets.push(el);} });
  d.querySelectorAll('.rd-timeline').forEach(function(el){targets.push(el);});
  if(reduce || !('IntersectionObserver' in w)){ targets.forEach(function(el){el.classList.add('in');}); }
  else {
    var io=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target);} }); },{threshold:0.1,rootMargin:'0px 0px -30px 0px'});
    targets.forEach(function(el){io.observe(el);});
    // safety: never leave content hidden
    setTimeout(function(){ targets.forEach(function(el){ var r=el.getBoundingClientRect(); if(r.top<w.innerHeight) el.classList.add('in'); }); },2500);
  }
  if(reduce) return;
  // typing rotator
  d.querySelectorAll('.rd-rot').forEach(function(rot){
    var words=(rot.getAttribute('data-words')||'').split('|').filter(Boolean), txt=rot.querySelector('.rd-rot-txt');
    if(words.length<2||!txt) return;
    var wi=0, ci=words[0].length, del=true;
    function tick(){
      var word=words[wi];
      if(del){ ci--; txt.textContent=word.slice(0,ci); if(ci<=0){del=false; wi=(wi+1)%words.length;} setTimeout(tick,28); }
      else { var nw=words[wi]; ci++; txt.textContent=nw.slice(0,ci); if(ci>=nw.length){del=true; setTimeout(tick,2100);} else setTimeout(tick,55); }
    }
    setTimeout(tick,2600);
  });
  // count-up for numeric trust items (keeps the original text)
  d.querySelectorAll('.trust b').forEach(function(b){
    var m=b.textContent.match(/^(\d+)(.*)$/); if(!m) return;
    var end=+m[1], rest=m[2], done=false;
    var o=new IntersectionObserver(function(es){ if(!es[0].isIntersecting||done) return; done=true; o.disconnect();
      var t0=null; function step(ts){ if(!t0)t0=ts; var p=Math.min(1,(ts-t0)/1200); b.textContent=Math.round(end*(1-Math.pow(1-p,3)))+rest; if(p<1) requestAnimationFrame(step); }
      requestAnimationFrame(step); });
    o.observe(b);
  });
  // subtle parallax on large photos (desktop only)
  if(w.innerWidth>=900){
    var px=[].slice.call(d.querySelectorAll('.rd-office img, .rd-tei .photo img, .rd-prog-row-img img'));
    px.forEach(function(img){img.parentNode.setAttribute('data-parallax','');});
    var ticking=false;
    function upd(){ ticking=false; var vh=w.innerHeight; px.forEach(function(img){ var r=img.parentNode.getBoundingClientRect(); if(r.bottom<0||r.top>vh) return; var c=(r.top+r.height/2-vh/2)/vh; img.style.transform='scale(1.08) translateY('+(c*-18).toFixed(1)+'px)'; }); }
    w.addEventListener('scroll',function(){ if(!ticking){ticking=true; requestAnimationFrame(upd);} },{passive:true}); upd();
  }
})();
/* Reviews carousel (WB-4): infinite loop, autoplay ~5s, pause on hover/focus, prev/next, dots, swipe. */
(function(){
  var d=document, w=window;
  var reduce=w.matchMedia&&w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  [].forEach.call(d.querySelectorAll('[data-carousel]'),function(root){
    var track=root.querySelector('.rv-track'); if(!track) return;
    var slides=[].slice.call(track.children), n=slides.length; if(n<2) return;
    var vi=(d.documentElement.lang||'vi')==='vi';
    // clones for a seamless loop
    slides.forEach(function(s){ var c=s.cloneNode(true); c.setAttribute('aria-hidden','true'); c.classList.add('rv-clone'); c.removeAttribute('id'); track.appendChild(c); });
    root.classList.add('rv-ready');
    var all=track.children, i=0, timer=null, paused=false, busy=false;
    var dotsWrap=root.querySelector('.rv-dots'), dots=[];
    if(dotsWrap){ for(var k=0;k<n;k++){ (function(k){ var b=d.createElement('button'); b.type='button'; b.className='rv-dot';
      b.setAttribute('aria-label',(vi?'Xem đánh giá ':'Show review ')+(k+1)+' / '+n);
      b.addEventListener('click',function(){ go(k); restart(); }); dotsWrap.appendChild(b); dots.push(b); })(k); } }
    function pos(idx){ return all[idx]?all[idx].offsetLeft-all[0].offsetLeft:0; }
    function paint(anim){ track.style.transition=anim&&!reduce?'transform .55s cubic-bezier(.2,.7,.2,1)':'none'; track.style.transform='translateX('+(-pos(i))+'px)';
      var a=((i%n)+n)%n; dots.forEach(function(b,j){ b.setAttribute('aria-current',j===a?'true':'false'); }); }
    function go(idx){ i=idx; paint(true); }
    function next(){ if(busy) return; i++; paint(true); if(i>=n){ busy=true; setTimeout(function(){ i=0; paint(false); busy=false; }, reduce?0:580); } }
    function prev(){ if(busy) return; if(i<=0){ i=n; paint(false); void track.offsetWidth; } i--; paint(true); }
    var pb=root.querySelector('.rv-prev'), nb=root.querySelector('.rv-next');
    if(pb) pb.addEventListener('click',function(){ prev(); restart(); });
    if(nb) nb.addEventListener('click',function(){ next(); restart(); });
    function start(){ if(reduce||timer) return; timer=setInterval(function(){ if(!paused&&!d.hidden) next(); },5000); }
    function stop(){ clearInterval(timer); timer=null; }
    function restart(){ stop(); start(); }
    root.addEventListener('mouseenter',function(){ paused=true; });
    root.addEventListener('mouseleave',function(){ paused=false; });
    root.addEventListener('focusin',function(){ paused=true; });
    root.addEventListener('focusout',function(){ paused=false; });
    root.addEventListener('keydown',function(e){ if(e.key==='ArrowRight'){ next(); restart(); } else if(e.key==='ArrowLeft'){ prev(); restart(); } });
    var x0=null, y0=null;
    track.addEventListener('touchstart',function(e){ var t=e.touches[0]; x0=t.clientX; y0=t.clientY; paused=true; },{passive:true});
    track.addEventListener('touchend',function(e){ if(x0===null) return; var t=e.changedTouches[0], dx=t.clientX-x0, dy=t.clientY-y0; x0=null; paused=false;
      if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){ if(dx<0) next(); else prev(); restart(); } },{passive:true});
    var rt; w.addEventListener('resize',function(){ clearTimeout(rt); rt=setTimeout(function(){ paint(false); },120); });
    paint(false); start();
  });
})();
