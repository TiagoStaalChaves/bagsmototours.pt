"""Gera as páginas de cada tour (tour-<id>.html) a partir de src/tours.json, src/days.json e src/<id>.svg.
Uso: python3 src/build_tours.py   (a partir da pasta do site)"""
import json, re, html, datetime, os
B=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(B)
T=json.load(open(f"{B}/tours.json",encoding="utf-8")); D=json.load(open(f"{B}/days.json",encoding="utf-8"))
MES="janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
DIAS="segunda terça quarta quinta sexta sábado domingo".split()
e=html.escape
WA="351936746564"
def cap(s): return s[0].upper()+s[1:]
def meses(t):
    m=[cap(MES[x[0]-1]) for x in t["s"]]; m=list(dict.fromkeys(m))
    return m[0] if len(m)==1 else ", ".join(m[:-1])+" e "+m[-1]
def rng(t,s):
    a=datetime.date(2027,s[0],s[1]); b=a+datetime.timedelta(days=t["d"]-1); v=a-datetime.timedelta(days=1)
    span=f"{a.day}–{b.day} de {MES[a.month-1]}" if a.month==b.month else f"{a.day} de {MES[a.month-1]} – {b.day} de {MES[b.month-1]}"
    return span, f"{DIAS[a.weekday()]} a {DIAS[b.weekday()]}", f"{DIAS[v.weekday()]} {v.day} de {MES[v.month-1]}"
ICON={"cal":'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',"km":'<path d="M3 17a9 9 0 0 1 18 0"/><path d="M12 17l4-5"/>',
 "pin":'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',"road":'<path d="M8 3 4 21M16 3l4 18M12 4v3M12 11v3M12 18v2"/>',
 "bed":'<path d="M3 18V7M3 13h18v5M21 18v-3a3 3 0 0 0-3-3h-8v1"/><circle cx="7" cy="10" r="1.6"/>',"moto":'<circle cx="5.5" cy="16.5" r="3.5"/><circle cx="18.5" cy="16.5" r="3.5"/><path d="M5.5 16.5 9 10h5l4.5 6.5M14 10l-2-4h3"/>',
 "ok":'<path d="M5 12.5l4.5 4.5L19 7.5"/>',"no":'<path d="M6 6l12 12M18 6 6 18"/>',"flag":'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>'}
svg=lambda k:f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'
CSS=open(f"{B}/tour.css",encoding="utf-8").read()
for t in T:
    days=D[t["id"]]; kms=[int(re.sub(r"\D","",d["km"])) for d in days if d["km"]]
    mapa=open(f"{B}/{t['id']}.svg",encoding="utf-8").read()
    facts=[("cal",f'{t["d"]} dias',f'{t["nt"]} noites'),("km",f'{t["km"]} km',"100% on-road"),("pin",t["par"],"partida e chegada"),("road",t["dia"],"dia de partida"),("bed","Véspera","briefing com o grupo"),("flag",meses(t),"época 2027")]
    rows=[("Formato","Guiado · mota própria ou alugada"),("Partida e chegada",t["par"]),("Dia de partida",f'{t["dia"]} · encontro na véspera'),("Duração",f'{t["d"]} dias · {t["nt"]} noites'),("Distância total",f'{t["km"]} km'),("Maior etapa",f"{max(kms)} km" if kms else "—"),("Etapa média",f"{round(sum(kms)/len(kms))} km" if kms else "—"),("Época",meses(t))]
    dayhtml="".join(f'''<li class="day"><span class="dn">{d["n"]}</span><div class="dc"><div class="dh"><h3>{e(d["t"])}</h3>{f'<span class="kmb">{e(d["km"])} km</span>' if d["km"] else '<span class="kmb off">Sem mota</span>'}</div>
<p>{e(d["txt"])}</p>{f'<p class="chips">{"".join(f"<span>{e(x.strip())}</span>" for x in d["par"].split(",") if x.strip())}</p>' if d["par"] else ""}{f'<p class="alt"><b>Alternativa:</b> {e(d["alt"])}</p>' if d["alt"] and ("→" in d["alt"] or " km" in d["alt"]) else ""}{f'<p class="dor">{svg("bed")}<span>{e(d["dor"])}</span></p>' if d["dor"] and d["dor"]!="—" else ""}</div></li>''' for d in days)
    sa="".join((lambda r:f'<div class="sd"><div><b>{r[0]}</b><small>{r[1]} · véspera: {r[2]}</small></div><a class="btn" href="index.html#contacto" data-t="{e(t["n"])}">Contactar →</a></div>')(rng(t,s)) for s in t["s"])
    others="".join(f'<a class="ot" href="tour-{o["id"]}.html"><span style="background-image:url(img/{o["img"]}.jpg)"></span><b>{e(o["n"])}</b><small>{o["d"]} dias · {meses(o)}</small></a>' for o in T if o["id"]!=t["id"])
    page=f'''<!DOCTYPE html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["n"])} · BAGS Adventure Tours</title>
<meta name="claude:search" content="Página de detalhe de um tour guiado de mota em Portugal: foto grande, dados do tour, mapa da rota, itinerário dia a dia, o que está incluído, datas de 2027 e contacto. Página de produto de turismo de aventura.">
<meta name="description" content="{e(t["lead"])}">
<link rel="icon" type="image/png" href="img/logo.png">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="w">
  <a class="brand" href="index.html"><img src="img/logo.png" alt="BAGS"><span><b>BAGS</b><i>ADVENTURE TOURS</i></span></a>
  <nav class="nav"><a href="index.html#tours">Tours</a><a href="index.html#calendario">Calendário</a><a href="index.html#como">Como funciona</a><a href="index.html#quem">Quem somos</a><a href="index.html#videos">Galeria</a></nav>
  <a class="btn" href="index.html#contacto" data-t="{e(t["n"])}">Contactar</a>
</div></header>

<section class="hero" style="background-image:url(img/{t["img"]}.jpg)"><div class="w">
  <a class="back" href="index.html#tours">← Todos os tours</a>
  <p class="kick">Tour guiado de mota · {e(t["zona"])}</p>
  <h1>{e(t["n"])}</h1>
  <p class="sub">{e(t["lead"])}</p>
  <div class="ctas"><a class="btn" href="#datas">Datas 2027 →</a><a class="btn o" href="#itinerario">Ver itinerário</a></div>
</div></section>

<div class="facts"><div class="w"><ul>{"".join(f"<li>{svg(i)}<b>{e(a)}</b>{e(b)}</li>" for i,a,b in facts)}</ul></div></div>

<nav class="sub-nav"><div class="w"><a href="#resumo">Resumo</a><a href="#itinerario">Itinerário</a><a href="#inclui">O que inclui</a><a href="#datas">Datas e preço</a></div></nav>

<section class="sec" id="resumo"><div class="w rg">
  <div><h2>Resumo do tour</h2><p class="big">{e(t["resumo"])}</p>
  <dl class="tbl">{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a,b in rows)}</dl>
  <p class="note">Os km são distâncias mínimas por estrada. O percurso real costuma ser 10 a 25 % maior.</p></div>
  <figure class="map">{mapa}<figcaption>Mapa ilustrativo. O traçado detalhado para o GPS é entregue aos participantes depois da inscrição.</figcaption></figure>
</div></section>

<section class="sec it" id="itinerario"><div class="w">
  <h2>Itinerário dia a dia</h2>
  {f'<p class="warn">{e(t["nota"])}</p>' if t.get("nota") else '<p class="lead">Itinerário provisório, ainda a afinar.</p>'}
  <ol class="days">{dayhtml}</ol>
</div></section>

<section class="sec inc" id="inclui"><div class="w">
  <h2>O que inclui</h2>
  <div class="ig">
    <div class="box yes"><h3>Inclui</h3><ul>{"".join(f"<li>{svg('ok')}{e(x)}</li>" for x in t["inc"])}</ul></div>
    <div class="box no"><h3>Não inclui</h3><ul>{"".join(f"<li>{svg('no')}{e(x)}</li>" for x in ["Voos e transferes","Combustível","Almoços e jantares","Portagens e entradas em monumentos","Gorjetas e despesas pessoais"])}</ul></div>
    <div class="box ex"><h3>Opções</h3><ul><li>Pendura (passageiro)</li><li>Quarto individual</li><li>Noite extra antes ou depois do tour</li></ul>
      <p class="rent">{svg("moto")}Sem mota? Ajudamos-te com os contactos para alugar uma.</p></div>
  </div>
  <p class="note">Lista provisória, ainda a confirmar.</p>
</div></section>

<section class="sec cal" id="datas"><div class="w">
  <div class="hd"><div><h2>Datas e preço</h2><p class="lead">Saída à {t["dia"].lower()}{" de manhã" if t["dia"]=="Sábado" else ""} de {e(t["par"])}. Na véspera juntamo-nos para o briefing e o jantar.</p></div>
  <div class="price">Desde <b>— €</b><small>com mota própria · preços por definir</small></div></div>
  <div class="sl">{sa}</div>
  <p class="note">Datas provisórias, ainda a confirmar. Para grupos de amigos marcamos datas à medida.</p>
</div></section>

<section class="sec"><div class="w">
  <h2>Outros tours</h2>
  <div class="og">{others}</div>
</div></section>

<footer class="foot"><div class="w">
  <div class="fg">
    <div><a class="brand" href="index.html"><img src="img/logo.png" alt="BAGS"><span><b>BAGS</b><i>ADVENTURE TOURS</i></span></a><p>Tours guiados de mota em Portugal.<br>Almancil, Algarve</p></div>
    <div><h4>Tours</h4>{"".join(f'<a href="tour-{o["id"]}.html">{e(o["n"])}</a>' for o in T)}</div>
    <div><h4>BAGS</h4><a href="https://www.youtube.com/@BAGS-333">YouTube</a><a href="https://www.instagram.com/bags333.pt/">Instagram</a><a href="https://bags333.pt">Grupo BAGS</a></div>
    <div><h4>Informação</h4><a href="#">Termos e condições</a><a href="privacidade.html">Privacidade e cookies</a><a href="https://www.livroreclamacoes.pt">Livro de Reclamações</a></div>
  </div>
  <div class="legal"><span>Impulso Invicto – Unipessoal, Lda. · Empresa de animação turística · RNAAT n.º por atribuir</span><span>© 2027 BAGS Adventure Tours</span></div>
</div></footer>
<a class="wa" href="https://wa.me/{WA}?text={e(("Olá! Tenho interesse no tour "+t["n"]+".").replace(" ","%20"))}" aria-label="Falar connosco no WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg><span>WhatsApp</span></a>
<script>
{{document.addEventListener("click",ev=>{{const a=ev.target.closest("[data-t]");if(a){{try{{sessionStorage.setItem("bags_tour",a.dataset.t)}}catch(_){{}}}}}});}}
</script>
</body>
</html>'''
    open(f"{OUT}/tour-{t['id']}.html","w",encoding="utf-8").write(page)
    print("ok",t["id"],len(days),"dias")
