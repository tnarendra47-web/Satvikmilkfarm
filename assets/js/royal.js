/* Reveal-on-scroll for inner pages. Content stays visible if this fails. */
(function(){
  try{
    if(matchMedia('(prefers-reduced-motion:reduce)').matches||!('IntersectionObserver' in window))return;
    document.documentElement.classList.add('rjs');
    var sel='.bd-product__item,.satvik-blog-card,.contact__item,.bd-contact__item,.bd-about__thumb,.bd-about__content,.bd-service__item,.bd-gallery__item,.gallery-item,.satvik-blog-content h2,.satvik-article-img,.satvik-callout,.rgrid>div';
    var els=[].slice.call(document.querySelectorAll(sel));
    els.forEach(function(e,i){e.classList.add('rv');e.style.transitionDelay=Math.min((i%4)*80,240)+'ms'});
    var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    els.forEach(function(e){io.observe(e)});
    setTimeout(function(){els.forEach(function(e){e.classList.add('in')})},4500);
  }catch(e){}
})();
