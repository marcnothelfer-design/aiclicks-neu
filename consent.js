/* AIclicks Consent: Google Ads und Meta Pixel werden erst nach Einwilligung geladen.
   Entscheidung liegt im Local Storage ("cookie-consent") und ist über "Cookie-Einstellungen" im Footer jederzeit änderbar. */
(function(){
  var AW='AW-304314047', FB_ID='1385284170005589', KEY='cookie-consent';
  var DENIED={ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'};
  var GRANTED={ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'};
  window.dataLayer=window.dataLayer||[];
  window.gtag=window.gtag||function(){dataLayer.push(arguments);};
  gtag('consent','default',DENIED);

  function read(){try{return JSON.parse(localStorage.getItem(KEY)||'null');}catch(e){return null;}}
  function save(m){try{localStorage.setItem(KEY,JSON.stringify({necessary:true,analytics:m,marketing:m,timestamp:Date.now()}));}catch(e){}}

  var gLoaded=false;
  function loadGoogle(){
    if(gLoaded)return;gLoaded=true;
    gtag('js',new Date());gtag('config',AW);
    var s=document.createElement('script');s.async=true;
    s.src='https://www.googletagmanager.com/gtag/js?id='+AW;document.head.appendChild(s);
  }
  function loadMeta(){
    if(window.__fbqInit)return;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
    n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    window.__fbqInit=true;fbq('init',FB_ID);fbq('track','PageView');
  }
  function grant(){gtag('consent','update',GRANTED);loadGoogle();loadMeta();}
  function clearMarketing(){
    var host=location.hostname.replace(/^www\./,'');
    ['_gcl_au','_gcl_aw','_gcl_dc','_gcl_gb','_gcl_gs','_gcl_ag','_fbp','_fbc'].forEach(function(n){
      document.cookie=n+'=; Max-Age=0; path=/';
      document.cookie=n+'=; Max-Age=0; path=/; domain=.'+host;
    });
    try{localStorage.removeItem('_gcl_ls');}catch(e){}
  }

  var bar=null;
  function buildBar(){
    if(bar)return bar;
    var st=document.createElement('style');
    st.textContent='#aic-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:640px;margin:0 auto;background:#0b0e14;color:#eef2f8;border:1px solid #303a4b;border-radius:16px;padding:18px 20px;box-shadow:0 12px 32px -12px rgba(0,0,0,.5);font:15px/1.5 Inter,system-ui,sans-serif;display:none}'
      +'#aic-consent.show{display:block}#aic-consent p{margin:0 0 12px;color:#eef2f8;max-width:none}#aic-consent a{color:#00e0c6;text-decoration:underline}'
      +'#aic-consent .aic-btns{display:flex;gap:10px;flex-wrap:wrap}'
      +'#aic-consent button{flex:1 1 180px;min-height:46px;padding:11px 16px;font:600 15px/1.2 Inter,system-ui,sans-serif;border-radius:10px;cursor:pointer;border:1px solid #eef2f8;background:transparent;color:#eef2f8}'
      +'#aic-consent button.aic-yes{background:#00e0c6;border-color:#00e0c6;color:#06201c}'
      +'@media(max-width:760px){#aic-consent{bottom:84px}}';
    document.head.appendChild(st);
    bar=document.createElement('div');bar.id='aic-consent';
    bar.setAttribute('role','dialog');bar.setAttribute('aria-label','Cookie-Einwilligung');
    bar.innerHTML='<p><b>Cookies:</b> Wir nutzen Google Ads und Meta Pixel, um zu messen, welche Werbung funktioniert – erst nach Zustimmung. Die Auswahl lässt sich jederzeit über „Cookie-Einstellungen“ unten auf der Seite ändern. Details in der <a href="/datenschutz.html">Datenschutzerklärung</a>.</p>'
      +'<div class="aic-btns"><button type="button" class="aic-no">Nur notwendige</button><button type="button" class="aic-yes">Alle akzeptieren</button></div>';
    document.body.appendChild(bar);
    bar.querySelector('.aic-yes').addEventListener('click',function(){decide(true);});
    bar.querySelector('.aic-no').addEventListener('click',function(){decide(false);});
    return bar;
  }
  function show(){buildBar().classList.add('show');}
  function decide(m){
    var was=read();save(m);
    if(bar)bar.classList.remove('show');
    if(m){grant();}
    else{gtag('consent','update',DENIED);clearMarketing();if(was&&was.marketing){location.reload();}}
  }
  window.openCookieSettings=show;

  function addFooterLink(){
    if(document.querySelector('[data-cookie-settings]'))return;
    var links=document.querySelectorAll('footer a[href$="datenschutz.html"]');
    if(!links.length)return;
    var ref=links[links.length-1];
    var a=document.createElement('a');a.href='#';a.setAttribute('data-cookie-settings','');a.textContent='Cookie-Einstellungen';
    var sib=ref.nextSibling, dotted=(ref.previousSibling&&ref.previousSibling.nodeType===3&&ref.previousSibling.nodeValue.indexOf('·')>-1);
    ref.parentNode.insertBefore(a,sib);
    if(dotted)ref.parentNode.insertBefore(document.createTextNode(' · '),a);
  }
  document.addEventListener('click',function(e){
    var t=e.target&&e.target.closest?e.target.closest('[data-cookie-settings]'):null;
    if(t){e.preventDefault();show();}
  });

  var stored=read();
  if(stored&&stored.marketing){grant();}
  function ready(){addFooterLink();if(!stored)show();}
  if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',ready);}else{ready();}
})();
