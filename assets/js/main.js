(function(){
  var nav=document.querySelector('.nav'),burger=document.querySelector('.burger');
  if(burger){burger.addEventListener('click',function(){var o=nav.classList.toggle('open');if(o&&nav.getBoundingClientRect().top>0)window.scrollTo({top:nav.offsetTop,behavior:'instant'});burger.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';});}
  document.querySelectorAll('.menu>li>button').forEach(function(b){
    b.addEventListener('click',function(){
      if(window.matchMedia('(max-width:960px)').matches){var li=b.parentElement,o=li.classList.toggle('sub-open');b.setAttribute('aria-expanded',o);}
    });
  });
  // reveal on scroll
  var els=document.querySelectorAll('.reveal');
  els.forEach(function(el){var r=el.getBoundingClientRect();if(r.top<window.innerHeight)el.classList.add('in');});
  setTimeout(function(){els.forEach(function(el){el.classList.add('in');});},2500);
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
    els.forEach(function(el){io.observe(el);});
  } else els.forEach(function(el){el.classList.add('in');});
  // back to top
  var t=document.querySelector('.totop');
  window.addEventListener('scroll',function(){if(t)t.classList.toggle('show',window.scrollY>600);},{passive:true});
  // people filter
  var f=document.querySelector('[data-filter]');
  if(f){var items=document.querySelectorAll('[data-person]'),c=document.querySelector('[data-count]');
    f.addEventListener('input',function(){var q=f.value.trim().toLowerCase(),n=0;items.forEach(function(i){var m=i.textContent.toLowerCase().indexOf(q)>-1;i.style.display=m?'':'none';if(m)n++;});if(c)c.textContent=n+' member'+(n===1?'':'s');});}
  // table of contents highlight
  var toc=document.querySelectorAll('.toc a');
  if(toc.length&&'IntersectionObserver' in window){
    var map={};toc.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){toc.forEach(function(a){a.classList.remove('on');});var a=map[e.target.id];if(a)a.classList.add('on');}});},{rootMargin:'-30% 0px -60% 0px'});
    document.querySelectorAll('.doc article>section[id]').forEach(function(s){so.observe(s);});
  }
  // contact form -> opens mail client
  var cf=document.getElementById('contact-form');
  if(cf){cf.addEventListener('submit',function(ev){ev.preventDefault();var d=new FormData(cf);
    var body='Name: '+d.get('name')+'\nEmail: '+d.get('email')+'\nPhone: '+(d.get('phone')||'-')+'\nAffiliation: '+(d.get('org')||'-')+'\nQuery type: '+d.get('type')+'\n\n'+d.get('message');
    window.location.href='mailto:Support@iirfoundation.org?subject='+encodeURIComponent('[ETRUST 2027] '+d.get('type')+' – '+d.get('name'))+'&body='+encodeURIComponent(body);
    var s=document.getElementById('form-status');if(s)s.textContent='Your email app has opened with the message ready to send.';});}
  var y=document.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();
})();
(function(){
  var el=document.querySelector('[data-countdown]');if(!el)return;
  var t=new Date(el.getAttribute('data-countdown')).getTime(),q=function(k){return el.querySelector('[data-cd="'+k+'"]');};
  function pad(n){return n<10?'0'+n:''+n;}
  function tick(){var d=Math.max(0,t-Date.now()),s=Math.floor(d/1000);
    q('d').textContent=Math.floor(s/86400);q('h').textContent=pad(Math.floor(s%86400/3600));q('m').textContent=pad(Math.floor(s%3600/60));q('s').textContent=pad(s%60);}
  tick();setInterval(tick,1000);
})();
