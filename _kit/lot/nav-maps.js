// À coller dans javascript_tool sur une fiche Google Maps ouverte (tab du navigateur intégré).
// Renvoie nom, téléphone, horaires, avis + planche contact numérotée ; puis GET({cle:index,...}) et NEXT() pour rapatrier les photos (≤ 245 000 caractères par appel).
const W=ms=>new Promise(r=>setTimeout(r,ms));let h;for(let k=0;k<15;k++){await W(1000);h=document.querySelector('h1.DUwDvf');if(h&&h.innerText.trim())break}
await W(1500);const lab=[...document.querySelectorAll('[aria-label]')].map(e=>e.getAttribute('aria-label'));
const hours=[...new Set(lab.filter(a=>/^(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche),/i.test(a)))].map(a=>a.replace(", Copier les horaires d'ouverture",''));
const revs=[...document.querySelectorAll('.wiI7pd')].map(e=>e.innerText.slice(0,260)).slice(0,6);
const ph=(document.querySelector('button[data-item-id^="phone"]')||{}).innerText;
const b=document.querySelector('button[aria-label^="Photo de"]');if(b){b.click();await W(4000)}
for(let k=0;k<5;k++){document.querySelectorAll('div[role="main"] div').forEach(e=>{if(e.scrollHeight>e.clientHeight+100)e.scrollTop=e.scrollHeight});await W(900)}
const U=new Set();document.querySelectorAll('div[role="main"] [style*="googleusercontent"],div[role="main"] img[src*="googleusercontent"]').forEach(e=>{const s=e.src||(e.style.backgroundImage.match(/url\("?(.*?)"?\)/)||[])[1];if(s&&/gps-cs|grass-cs|\/p\/AF1Q/.test(s))U.add(s.replace(/=[^=\/]*$/,''))});
window.PH=[...U];
window.toJ=async(u,W,q)=>{const b=await fetch(u).then(r=>{if(!r.ok)throw 0;return r.blob()});const im=await createImageBitmap(b);const s=Math.min(1,W/im.width);const c=document.createElement('canvas');c.width=Math.round(im.width*s);c.height=Math.round(im.height*s);c.getContext('2d').drawImage(im,0,0,c.width,c.height);return c.toDataURL('image/jpeg',q)};
window.SHEET=async()=>{const L=PH.slice(0,24);const T=await Promise.all(L.map(u=>toJ(u+'=w260',260,.55).catch(()=>null)));const W=160,H=160,cols=8,rows=Math.ceil(L.length/cols);const c=document.createElement('canvas');c.width=W*cols;c.height=(H+14)*rows;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.font='bold 13px sans-serif';for(let i=0;i<L.length;i++){if(!T[i])continue;const im=new Image();im.src=T[i];await im.decode();const s=Math.max(W/im.width,H/im.height);const cx=(i%cols)*W,cy=Math.floor(i/cols)*(H+14);x.save();x.beginPath();x.rect(cx,cy,W-3,H);x.clip();x.drawImage(im,cx+(W-im.width*s)/2,cy+(H-im.height*s)/2,im.width*s,im.height*s);x.restore();x.fillStyle='#d00';x.fillText(i,cx+4,cy+H+12)}return c.toDataURL('image/jpeg',.55)};
window.GET=async(pick)=>{window.Q=[];for(const [k,i] of Object.entries(pick)){Q.push([k,await toJ(PH[i]+'=w900',700,.58)])}return Q.map(x=>x[0]+':'+x[1].length).join(' ')};
window.NEXT=()=>{const o={};let n=0;while(Q.length&&(n+Q[0][1].length<245000||n==0)){const [k,d]=Q.shift();o[k]=d;n+=d.length}o._left=Q.length;if(n<100000)o._pad='x'.repeat(100001-n);return JSON.stringify(o)};
const sh=await SHEET();JSON.stringify({h1:h.innerText,ph,hours,revs,n:PH.length,sheet:sh,_pad:'x'.repeat(100001)})
