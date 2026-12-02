import sys,os,html,json,random,string
sys.path.insert(0,'/home/claude/maquette/_kit');import lib,rules2
E=html.escape
J=['Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi','Dimanche']
GC='<script data-goatcounter="https://julianjulian.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
def mn(s):h,m=s.split(':');return int(h)*60+int(m)
def fh(s):
    h,m=s.split(':');return '%d h%s'%(int(h),'' if m=='00' else ' '+m)
def hdict(h):
    H={str(i):[] for i in range(7)}
    for i,d in enumerate(h):
        for a,b in (d or []):H[str((i+1)%7)].append([mn(a),mn(b)])
    return H
def hrows(h):
    o=[]
    for i,d in enumerate(h):
        t='Fermé' if not d else ' · '.join('%s – %s'%(fh(a),fh(b)) for a,b in d)
        o.append('<li data-j="%d"><b>%s</b><span>%s</span></li>'%((i+1)%7,J[i],t))
    return ''.join(o)
def build(c):
    d=os.environ.get('LOT','/home/claude/lot')+'/'+c['k'];ph=c['photos']  # {key:(crop,w,q)}
    vars_=lib.imgvars(d,ph)
    t=c['t'];ft,fb=t['ft'],t['fb']
    fonts=lib.fontface(ft[0],ft[1],weight=ft[2])+lib.fontface(fb[0],fb[1]+'-latin-400-normal',weight='400')+lib.fontface(fb[0],fb[1]+'-latin-600-normal',weight='600')
    soc=''.join(f'<a class="sc" href="{u}" target="_blank" rel="noopener" aria-label="{n}">@@I_{i}@@</a>' for n,i,u in c['soc'])
    prods=''.join(f'<figure class="pr"><div class="im" style="background-image:var(--img-{k})"></div><figcaption><b>{E(a)}</b>{"<span>"+E(b)+"</span>" if b else ""}</figcaption></figure>' for k,a,b in c['prods'])
    avis=''.join(f'<blockquote><p>« {E(q)} »</p><cite>{E(w)}</cite></blockquote>' for q,w in c['avis'])
    tags=''.join(f'<li>{E(x)}</li>' for x in c['tags'])
    maps='https://www.google.com/maps/search/?api=1&query='+c['mapq']
    css=fonts+f''':root{{--bg:{t['bg']};--ink:{t['ink']};--a:{t['a']};--a2:{t['a2']};--dk:{t['dk']};--c1:{t['a']};--c2:{t['a']};--c2t:#fff;--fT:"{ft[0]}",Georgia,serif;--fB:"{fb[0]}",system-ui,sans-serif;--jb:rgba(255,255,255,.25);{vars_}}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}body{{font:16px/1.6 var(--fB);color:var(--ink);background:var(--bg);overflow-x:hidden}}a{{color:inherit}}
.w{{max-width:1160px;margin:0 auto;padding:0 20px}}
.top{{position:sticky;top:0;z-index:40;background:var(--dk);color:#fff}}.top .w{{display:flex;align-items:center;gap:14px;height:64px}}
.lg{{display:flex;align-items:center;gap:10px;text-decoration:none;flex:1;min-width:0}}.lg i{{width:42px;height:42px;border-radius:50%;background:var(--img-logo,var(--a)) center/cover;flex:none;border:2px solid var(--a2);display:grid;place-items:center;font:700 20px var(--fT);font-style:normal;color:#fff}}.lg b{{font:{ft[2]} 21px/1 var(--fT);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.top nav{{display:flex;gap:22px;font-weight:600;font-size:15px}}.top nav a{{text-decoration:none;opacity:.85}}.top nav a:hover{{opacity:1;color:var(--a2)}}
.sc{{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.12);color:#fff;flex:none}}.sc svg{{width:20px;height:20px}}.sc:hover{{background:var(--a)}}
@media(max-width:860px){{.top nav{{display:none}}}}
.hero{{position:relative;min-height:min(86vh,720px);display:flex;align-items:flex-end;color:#fff;background:var(--dk)}}
.hero .bg{{position:absolute;inset:0;background:var(--img-hero) center/cover}}.hero .bg:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.1) 35%,rgba(0,0,0,.82))}}
.hero .w{{position:relative;padding-bottom:54px;padding-top:120px;width:100%}}
.k{{font:600 12.5px var(--fB);letter-spacing:.22em;text-transform:uppercase;color:var(--a2)}}
h1{{font:{ft[2]} clamp(44px,8vw,92px)/.95 var(--fT);margin:12px 0 16px;max-width:14ch}}
.hero p.s{{font-size:clamp(16px,2vw,19px);max-width:560px;opacity:.95}}
.etat{{display:inline-flex;align-items:center;gap:8px;font-size:14px;background:rgba(255,255,255,.14);padding:6px 13px;border-radius:99px;margin-top:16px;backdrop-filter:blur(4px)}}.etat:before{{content:"";width:9px;height:9px;border-radius:50%;background:#bbb}}#past.on:before{{background:#35d07f}}
.btns{{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}}.btn{{display:inline-flex;align-items:center;gap:8px;padding:14px 22px;border-radius:99px;text-decoration:none;font-weight:600;font-size:15.5px;border:2px solid #fff;color:#fff}}.btn svg{{width:17px;height:17px}}.btn.p{{background:var(--a);border-color:var(--a)}}.btn.d{{border-color:var(--a);color:var(--a)}}
.note{{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px;list-style:none}}.note li{{font-size:13.5px;border:1px solid rgba(255,255,255,.35);padding:5px 12px;border-radius:99px}}
section{{padding:clamp(56px,8vw,96px) 0}}h2{{font:{ft[2]} clamp(32px,5vw,52px)/1.02 var(--fT);margin:8px 0 14px}}.sub{{max-width:640px;opacity:.85;font-size:17px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:34px}}@media(max-width:860px){{.grid{{grid-template-columns:1fr 1fr}}}}@media(max-width:520px){{.grid{{grid-template-columns:1fr}}}}
.pr{{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.08)}}.pr .im{{aspect-ratio:4/3;background-size:cover;background-position:center}}.pr figcaption{{padding:14px 16px}}.pr b{{display:block;font:{ft[2]} 21px/1.15 var(--fT)}}.pr span{{display:block;font-size:14.5px;opacity:.75;margin-top:3px}}
.split{{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}}@media(max-width:860px){{.split{{grid-template-columns:1fr}}}}
.ph2{{aspect-ratio:4/5;border-radius:16px;background:var(--img-side) center/cover;box-shadow:0 22px 50px rgba(0,0,0,.2)}}
.dark{{background:var(--dk);color:#fff}}.dark .sub{{opacity:.8}}
.av{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}}@media(max-width:860px){{.av{{grid-template-columns:1fr}}}}
blockquote{{background:rgba(255,255,255,.07);border-left:4px solid var(--a2);padding:20px 20px 16px;border-radius:0 12px 12px 0}}blockquote p{{font-size:16px}}cite{{display:block;margin-top:10px;font-style:normal;font-size:13.5px;color:var(--a2)}}
.stars{{color:var(--a2);font-size:20px;letter-spacing:3px}}
#heures{{list-style:none;margin-top:18px;border-radius:12px;overflow:hidden;border:1px solid rgba(0,0,0,.1);background:#fff}}#heures li{{display:flex;justify-content:space-between;gap:12px;padding:11px 16px;border-bottom:1px solid rgba(0,0,0,.07)}}#heures li:last-child{{border:0}}#heures li.auj{{background:var(--a);color:#fff;font-weight:600}}
.inf{{list-style:none;display:grid;gap:12px;margin-top:20px}}.inf li{{display:flex;gap:12px;align-items:flex-start}}.inf svg{{width:22px;height:22px;flex:none;color:var(--a);margin-top:2px}}
.map{{border-radius:16px;overflow:hidden;min-height:380px;border:1px solid rgba(0,0,0,.1)}}.map iframe{{width:100%;height:100%;min-height:380px;border:0;display:block}}
footer{{background:var(--dk);color:rgba(255,255,255,.8);padding:44px 0 34px;text-align:center;font-size:14.5px}}footer b{{font:{ft[2]} 24px var(--fT);color:#fff;display:block;margin-bottom:6px}}
.jaune{{max-width:640px;margin:22px auto 0;background:#fff3b8;color:#3b3200;border:1px dashed #b89b1a;border-radius:8px;padding:8px 12px;font:400 13px/1.45 system-ui,sans-serif;text-align:left}}.jaune b{{font:700 13px/1.45 system-ui,sans-serif;color:#3b3200;display:inline;margin:0}}
.mb{{display:none}}@media(max-width:860px){{.mb{{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:45;background:var(--dk);padding:8px 10px calc(8px + env(safe-area-inset-bottom));gap:8px}}.mb a{{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;padding:12px 6px;border-radius:99px;text-decoration:none;font-weight:600;font-size:14.5px;color:#fff;border:1px solid rgba(255,255,255,.3)}}.mb a.p{{background:var(--a);border-color:var(--a)}}.mb svg{{width:16px;height:16px}}body{{padding-bottom:70px}}}}
'''
    NOH=c['h'] is None
    H=hdict(c['h'] or [None]*7)
    page=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{E(c['name'])} · {E(c['title'])}</title><meta name="description" content="{E(c['desc'])}">
<style>{css}</style>{GC}</head><body>
<header class="top"><div class="w"><a class="lg" href="#"><i>{"" if "logo" in ph else E(c["name"][0])}</i><b>{E(c['name'])}</b></a><nav><a href="#produits">{E(c['prodlabel'])}</a><a href="#avis">Avis</a><a href="#infos">{E(c.get('infoh2','Horaires & accès'))}</a></nav>{soc}</div></header>
<section class="hero" style="padding:0"><div class="bg"></div><div class="w">
<span class="k">{E(c['kick'])}</span><h1>{E(c['h1'])}</h1><p class="s">{E(c['lead'])}</p>
{"" if NOH else '<div><span class="etat" id="past"><span id="etat">Horaires</span></span></div>'}
<div class="btns"><a class="btn p" href="#produits">@@I_FL@@ {E(c.get('btn1','Voir les '+c['prodlabel'].lower()))}</a><a class="btn" href="tel:{c['telh']}">@@I_TEL@@ {c['tel']}</a><a class="btn" href="#" data-resa>{E(c['resa'])}</a></div>
<ul class="note">{tags}</ul></div></section>
<section id="produits"><div class="w"><span class="k" style="color:var(--a)">{E(c['prodkick'])}</span><h2>{E(c['prodh2'])}</h2><p class="sub">{E(c['prodsub'])}</p><div class="grid">{prods}</div></div></section>
<section class="dark" id="avis"><div class="w split"><div><span class="k">Avis Google</span><h2>{E(c['avish2'])}</h2><div class="stars">★★★★★</div><p class="sub" style="margin-top:6px">{c['note']} sur 5 · {c['nb']} avis Google</p><div class="av" style="grid-template-columns:1fr">{avis}</div></div><div class="ph2"></div></div></section>
<section id="infos"><div class="w split" style="align-items:start"><div><span class="k" style="color:var(--a)">{E(c.get('infok','Venir'))}</span><h2>{E(c.get('infoh2','Horaires & accès'))}</h2>{'<p class="sub">'+E(c.get('nohtxt','Horaires à ajouter : ils ne sont indiqués ni sur votre fiche Google ni sur votre page Facebook.'))+'</p>' if NOH else '<ul id="heures">'+hrows(c['h'])+'</ul>'}
<ul class="inf"><li>@@I_PIN@@<div><b>{E(c['addr1'])}</b><br>{E(c['addr2'])}<br><a href="{maps}" target="_blank" rel="noopener">Itinéraire →</a></div></li><li>@@I_TEL@@<div><a href="tel:{c['telh']}"><b>{c['tel']}</b></a></div></li></ul></div>
<div class="map"><iframe loading="lazy" title="Plan" src="https://www.google.com/maps?q={c['mapq']}&output=embed"></iframe></div></div></section>
<footer><div class="w"><b>{E(c['name'])}</b>{E(c['addr1'])} · {E(c['addr2'])} · <a href="tel:{c['telh']}">{c['tel']}</a>
@@JLC@@<div class="jaune"><b>Note pour vous (maquette) :</b> {E(c['jaune'])}</div></div></footer>
<div class="mb"><a class="p" href="tel:{c['telh']}">@@I_TEL@@ Appeler</a><a href="#produits">@@I_FL@@ {E(c['prodlabel'])}</a><a href="{maps}" target="_blank" rel="noopener">@@I_PIN@@ {E(c.get('mbmap','Y aller'))}</a></div>
{'' if NOH else '<script>'+lib.hours_js(H)+'</script>'}</body></html>'''
    page=rules2.apply(page,dict(tel=c['tel'],telh=c['telh'],fav=(c['name'][0],t['a'],'#fff'),mode='devis',devis_titre=c['resa'],devis_qui=c['qui']))
    page=page.replace('https://lrcttt.github.io/maquette/','https://jlc-service.fr/')
    slug=c.get('slug') or ''.join(random.choices(string.ascii_lowercase+string.digits,k=6))+'-'+c['k2']
    out='/home/claude/maquette/'+slug;os.makedirs(out,exist_ok=True)
    lib.finish(page,out+'/index.html');return slug
