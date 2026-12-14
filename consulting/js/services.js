/* Services: icon tabs show one panel at a time. Without JavaScript every panel stays visible. */
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.stab')),panels=[].slice.call(document.querySelectorAll('.spanel'));
  if(!tabs.length)return;
  function show(id,focus){
    var ok=false;
    tabs.forEach(function(t){var on=t.id==='t-'+id;if(on)ok=true;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;if(on&&focus)t.focus()});
    if(!ok)return false;
    panels.forEach(function(p){p.hidden=p.id!=='p-'+id});return true;
  }
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(e){e.preventDefault();var id=t.id.slice(2);show(id);try{history.replaceState(null,'','#'+id)}catch(x){}});
    t.addEventListener('keydown',function(e){var n=-1;
      if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(i+1)%tabs.length;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(i+tabs.length-1)%tabs.length;
      else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;
      if(n>-1){e.preventDefault();var id=tabs[n].id.slice(2);show(id,true);try{history.replaceState(null,'','#'+id)}catch(x){}}});
  });
  var h=(location.hash||'').slice(1);
  if(!show(h))show('process-clarity');
  window.addEventListener('hashchange',function(){show((location.hash||'').slice(1))});
})();
