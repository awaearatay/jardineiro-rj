"""Gera o site na pasta ../site a partir de negocio.json, servicos.json, bairros.json e blog.json."""
import hashlib, html, json, pathlib, shutil, unicodedata, urllib.parse
from artes import arte
AQUI = pathlib.Path(__file__).parent; OUT = AQUI.parent / "site"
N = json.loads((AQUI/"negocio.json").read_text("utf-8")); B = json.loads((AQUI/"bairros.json").read_text("utf-8")); P = json.loads((AQUI/"blog.json").read_text("utf-8")); S = json.loads((AQUI/"servicos.json").read_text("utf-8")); SV = {s["id"]: s for s in S}
PRIORIDADES = json.loads((AQUI/"prioridades.json").read_text("utf-8"))
for b in B:
    b.update(PRIORIDADES.get(b["arquivo"], {}))
shutil.rmtree(OUT, ignore_errors=True); shutil.copytree(AQUI/"estatico", OUT, ignore=lambda d, l: [f for f in l if f.endswith(".webp") and pathlib.Path(d).name == "fotos" and (AQUI/"estatico/artes"/f).exists()])
e = html.escape; D = N["dominio"]; PUB = N["publicar"]; TEL = "+" + N["whatsapp"]; feitas = []
VCSS = hashlib.md5((AQUI/"estatico/style.css").read_bytes()).hexdigest()[:8]  # muda quando o estilo muda, para o navegador não usar o antigo
VJS = hashlib.md5((AQUI/"estatico/site.js").read_bytes()).hexdigest()[:8]
def zap(t): return e(f'https://wa.me/{N["whatsapp"]}?text=' + urllib.parse.quote(t))
FOLHA = '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 45C6 38 3 21 7 6c14 4 20 18 17 39Z" fill="#098c59"/><path d="M26 45c-1-16 5-25 19-29 1 15-5 26-19 29Z" fill="COR"/></svg>'
def logo(cor): return FOLHA.replace("COR", cor) + "<b>Jardineiro RJ<small>JARDIM BEM CUIDADO</small></b>"
def botao(txt, msg): return f'<a class="button" href="{zap(msg)}">{e(txt)}&nbsp;↗</a>'
ONDA = "M0 42" + "c70 0 130 76 200 76s130-76 200-76" * 15  # 6000px: cinco trechos de 1200px, cada um com três curvas
FRASE = "Jardim bem cuidado ✦ Peça seu orçamento pelo WhatsApp ✦ Poda, grama, plantio e limpeza ✦ Casas, condomínios e empresas ✦ "
VOLTA = 1299.512  # comprimento da curva em um trecho: a frase ocupa um trecho exato, por isso a repetição não tem emenda (os -4 descontam o espaço que o navegador soma entre as letras)
FAIXA = f'''<a class="onda" href="{zap("Olá! Vim pelo site e gostaria de um orçamento de jardinagem.")}" aria-label="Peça seu orçamento de jardinagem pelo WhatsApp"><svg height="160" aria-hidden="true" focusable="false"><path class="onda-baixo" d="{ONDA}V160H0Z"/><path class="onda-fita" id="curva" d="{ONDA}"/><text class="onda-texto" dy="6"><textPath href="#curva" startOffset="0" textLength="{VOLTA * 6 - 4:.2f}">{(FRASE * 6).strip()}&#160;<animate attributeName="startOffset" from="0" to="-{VOLTA}" dur="26s" repeatCount="indefinite"/></textPath></text></svg></a>'''
def ps(l): return "".join(f"<p>{e(x)}</p>" for x in l)
def cab(rot, t): return f'<p class="eyebrow">{e(rot)}</p><h2>{e(t)}</h2>'
def topo(rot, h1, em, frase, btn, msg, img): return f"""<section class="hero" id="inicio"><div class="hero-copy"><p class="eyebrow">{e(rot)}</p><h1>{e(h1)} <em>{e(em)}</em></h1><p>{e(frase)}</p>{botao(btn, msg)}<p class="micro">Fale pelo WhatsApp. Serviços e datas sujeitos à disponibilidade.</p><div class="hero-notes"><span>❧ Cuidado com as plantas</span><span>⌂ Casas, condomínios e empresas</span></div></div>
<div class="hero-photo">{arte(img, N["telefone"], prioridade=True)}</div></section>"""
def intro(rot, t, textos): return f'<section class="section">{cab(rot, t)}<div class="local-columns"><div>{ps(textos)}</div><aside><h3>Fale com o Jardineiro RJ</h3><p>Diga o bairro e mande fotos da área.</p><a href="contato.html">Ver página de contato</a></aside></div></section>'
def lugares(rot, t, grupos): return f'<section class="section lugares" id="lugares">{cab(rot, t)}' + '<div class="grupos">' + "".join(f'<div><h3>{e(g["titulo"])}</h3><ul>' + "".join(f'<li><strong>{e(l["nome"])}</strong>: {e(l["texto"])}</li>' for l in g["itens"]) + "</ul></div>" for g in grupos) + '</div><p class="note">Lugares pesquisados em dezembro de 2026. O Jardineiro RJ não tem vínculo com eles. Confirme horários e acesso antes de ir. Parte dos nomes vem do <a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap</a>, © colaboradores.</p></section>'
OUTRA = {"cerca": "jardineiro-barra-da-tijuca", "grama": "jardineiro-campo-grande", "plantio": "jardineiro-tijuca", "limpeza": "jardineiro-freguesia", "manutencao": "jardineiro-grajau", "vasos": "jardineiro-laranjeiras"}  # evita repetir a imagem do topo
HOSPITAIS = '<article><div class="arte-box">' + arte("hospitais", espelhada=True) + '</div><div><h3><a class="titulo" href="jardinagem-para-hospitais.html">Jardim de hospitais</a></h3><p>Canteiros, entrada e pátio de hospitais e clínicas. O horário é combinado para não atrapalhar pacientes e visitas.</p><a href="jardinagem-para-hospitais.html">Ver hospitais →</a></div></article>'
def servicos(t, topo_img="", pular="", extra=HOSPITAIS): return f'<section class="section services" id="servicos">{cab("SERVIÇOS", t)}<div class="cards">' + "".join(f'<article><div class="arte-box">{arte(OUTRA[s["id"]] if s["id"] == topo_img else s["id"], espelhada=i % 2)}</div><div><h3><a class="titulo" href="{SV[s["id"]]["arquivo"]}">{e(s["nome"])}</a></h3><p>{e(s["texto"])}</p><a href="{zap("Olá! Vim pelo site e quero um orçamento de " + s["nome"].lower() + ".")}">Pedir orçamento →</a></div></article>' for i, s in enumerate(N["servicos"]) if s["id"] != pular) + extra + "</div></section>"
L = json.loads((AQUI/"locais.json").read_text("utf-8"))  # páginas por tipo de local
QUADROS = [("Casas", "Jardim de frente, quintal, varanda e área da piscina.", "#servicos", "Ver os serviços"), ("Condomínios", "Canteiros, gramado e portaria. Da Península e do Novo Leblon, na Barra, ao Rio 2.", L[0]["arquivo"], "Jardineiro para condomínio"), ("Empresas", "Entrada, estacionamento e pátio. Dos centros empresariais da Barra aos prédios do Centro.", L[1]["arquivo"], "Jardinagem para empresas"), ("Hospitais", "Entrada, canteiros e pátio de hospitais e clínicas. Da Barra e de Botafogo à Tijuca e ao Centro.", L[3]["arquivo"], "Jardinagem para hospitais"), ("Cemitérios", "Grama e plantas do jazigo. São João Batista, Caju, Inhaúma, Irajá e outros.", L[2]["arquivo"], "Jardineiro de cemitério"), ("Outros locais", "Sítio, escola, igreja ou clube. Mande a foto e consulte.", "contato.html", "Falar conosco")]
AVISO = '<p class="note">Os nomes indicam locais da região onde o serviço pode ser pedido. Não representam parceria.</p>'
def locais(): return f'<section class="section" id="locais">{cab("ONDE FAZEMOS O SERVIÇO", "Casas, condomínios, empresas, hospitais, cemitérios e mais")}<div class="contatos locais">' + "".join(f'<div><h3>{e(t)}</h3><p>{e(x)}</p><a href="{u}">{e(r)}</a></div>' for t, x, u, r in QUADROS) + f"</div>{AVISO}</section>"
def frentes(t, l): return f'<section class="section lugares frentes">{cab("PARA CADA NECESSIDADE", t)}<ul>' + "".join(f'<li><a href="{SV[i]["arquivo"]}"><strong>{e(SV[i]["h1"])}</strong></a>: {e(x)}</li>' for i, x in l) + "</ul></section>"
def fontes(l): return '<p class="note">Fontes: ' + "; ".join(f'<a href="{e(u)}" rel="noopener">{e(t)}</a>' for t, u in l) + ".</p>" if l else ""
def guia(b): return '<article class="section artigo">' + "".join(f"<h2>{e(t)}</h2>{ps(l)}" for t, l in b["blocos"]) + "</article>" + f'<div class="section fontes">{fontes(b["fontes"])}</div>' if b.get("blocos") else ""
def faq(l, t): return f'<section class="section faq" id="duvidas">{cab("DÚVIDAS FREQUENTES", t)}' + "".join(f"<details><summary>{e(p)}</summary><p>{e(r)}</p></details>" for p, r in l) + "</section>"
def area(t, lugar, links):
    q = urllib.parse.quote(lugar)
    mapa = f'<iframe title="Mapa: {e(lugar)}" src="https://www.google.com/maps?q={q}&amp;output=embed" loading="lazy"></iframe>' if PUB else '<p class="mapa">O mapa do Google aparece aqui no site publicado.</p>'
    return f'<section class="section" id="bairros">{cab("ONDE ATENDEMOS", t)}{mapa}<p class="local-links">{links}</p></section>'
def lk(b): return f'<a href="{b["arquivo"]}">{e(b["nome"])}</a>'
def bairros_prioritarios():
    ordem = list(PRIORIDADES)
    itens = [next(b for b in B if b["arquivo"] == arq) for arq in ordem]
    return '<section class="section lugares" id="bairros-prioritarios">' + cab("ATENDIMENTO LOCAL", "Jardinagem na sua região") + '<p>Atendemos estes bairros. Veja os serviços e como solicitar seu orçamento:</p><p class="local-links">' + " · ".join(f'<a href="{b["arquivo"]}">Jardineiro em {e("Oswaldo Cruz" if b["arquivo"] == "jardineiro-osvaldo-cruz.html" else b["nome"])}</a>' for b in itens) + '</p><p><a href="https://maps.google.com/maps?cid=11239346690120793958" rel="noopener">Veja o Jardineiro RJ no Google Maps</a>. Já contratou nossos serviços? <a href="https://search.google.com/local/writereview?placeid=ChIJV2j_Dk9jmQARZr8cHEQu-ps" rel="noopener">Compartilhe sua avaliação sincera</a>.</p></section>'
def zonas():
    z = {}
    for b in B: z.setdefault(b["regiao"].split(" ·")[0], []).append(lk(b))
    return "<strong>Veja a página do seu bairro:</strong></p>" + "".join(f'<details><summary>{e(k)} ({len(v)})</summary><p class="local-links">{" · ".join(sorted(v, key=lambda x: unicodedata.normalize("NFKD", x.split(">")[1])))}</p></details>' for k, v in z.items()) + "<p>Não achou o seu bairro? Pergunte pelo WhatsApp."
def menu(arq):  # marca só a seção aberta; serviços e bairros fazem parte do Início
    aberta = "blog.html" if arq.startswith("blog") else arq if arq == "contato.html" else "index.html"
    return "".join(f'<a{(" class=ativo" + (" aria-current=page" if arq == u else "")) if u == aberta else ""} href="{u}">{t}</a>' for u, t in (("index.html", "Início"), ("blog.html", "Blog"), ("contato.html", "Contato")))
def pagina(arq, titulo, desc, corpo, faixa, trilha=None, extra=(), pai=("Bairros atendidos", "index.html#bairros"), raiz="", tags=""):
    url = D + "/" + ("" if arq == "index.html" else arq); feitas.append(url)
    g = [{"@type": "HomeAndConstructionBusiness", "@id": D+"/#empresa", "name": "Jardineiro RJ", "url": D+"/", "telephone": TEL, "image": D+"/compartilhar.jpg", "areaServed": {"@type": "City", "name": "Rio de Janeiro"}}, *extra]
    if trilha: g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": D+"/"}, {"@type": "ListItem", "position": 2, "name": trilha, "item": url}]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")
    cam = f'<nav class="caminho" aria-label="Você está aqui"><a href="index.html">Início</a><span>/</span>{f"""<a href="{pai[1]}">{pai[0]}</a><span>/</span>""" if pai else ""}<span aria-current="page">{e(trilha)}</span></nav>' if trilha else ""
    aviso = "" if PUB else '<p class="previa">Prévia para aprovação. Ainda não está publicado.</p>'
    serv = "".join(f'<a href="{SV[s["id"]]["arquivo"]}">{e(s["nome"])}</a>' for s in N["servicos"])
    (OUT/arq).write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<meta name="claude:search" content="Prévia do site Jardineiro RJ, com serviços de jardinagem, ruas, praças e parques para passear, dúvidas e contato por WhatsApp. Visual claro em verde-água, creme e azul-petróleo.">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}">
{f"""<meta name="keywords" content="{e(tags)}">""" if tags else ""}<meta name="robots" content="{"index, follow, max-image-preview:large" if PUB else "noindex"}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#173E4D">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{D}/compartilhar.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css?v={VCSS}">
<script type="application/ld+json">{ld}</script></head><body>
{aviso}<div class="topbar"><span>⌖ {e(faixa)}</span><a href="tel:{TEL}">{N["telefone"]}</a></div>
<header><a class="brand" href="index.html" aria-label="Jardineiro RJ, início">{logo("#6fae3a")}</a><nav aria-label="Menu principal">{menu(arq)}</nav></header>
{cam}<main>{corpo}</main>
<footer><div class="footer-grid"><div><a class="brand" href="index.html" aria-label="Jardineiro RJ, início">{logo("#8fd05a")}</a><p>Um jardim bem cuidado faz a diferença.</p></div>
<div><h3>Links rápidos</h3><a href="index.html">Início</a><a href="{raiz}#servicos">Serviços</a><a href="{"" if "id=\"lugares\"" in corpo else "index.html"}#lugares">Lugares para passear</a><a href="{raiz}#duvidas">Dúvidas</a><a href="blog.html">Blog</a><a href="index.html#bairros">Bairros atendidos</a><a href="contato.html">Contato</a></div>
<div><h3>Nossos serviços</h3>{serv}</div>
<div><h3>Onde atendemos</h3>{"".join(f"""<a href="{l["arquivo"]}">{l["h1"]}</a>""" for l in L)}<h3 class="sub">Contato</h3><a href="{zap("Olá! Vim pelo site.")}">WhatsApp: {N["telefone"]}</a><a href="tel:{TEL}">Ligar: {N["telefone"]}</a><p>Atendimento em bairros do Rio de Janeiro/RJ</p><p>Imagens ilustrativas.</p></div></div>
<div class="copyright">© <span id="ano">2026</span> Jardineiro RJ. Todos os direitos reservados.</div></footer>
<a class="floating" href="{zap("Olá! Vim pelo site e gostaria de um orçamento de jardinagem.")}">WhatsApp ↗</a>
<a class="ao-topo fora" href="#" aria-label="Voltar ao topo da página" title="Voltar ao topo"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" d="M12 20V5M5 12l7-7 7 7"/></svg></a>
<script src="site.js?v={VJS}"></script></body></html>""", encoding="utf-8")
msg = "Olá! Vim pelo site e gostaria de um orçamento de jardinagem."
pagina("index.html", "Jardineiro no Rio de Janeiro, RJ | Jardineiro RJ", f'Jardineiro no Rio de Janeiro para casas, condomínios, empresas, hospitais e cemitérios: poda, grama e plantio. WhatsApp {N["telefone"]}.',
  topo("RIO DE JANEIRO · RJ", "Jardineiro", "no Rio de Janeiro", "Poda, grama, plantio e manutenção para casas, condomínios, empresas, hospitais, cemitérios e outros locais.", "Pedir orçamento", msg, "inicio")
  + intro("COMO É CUIDAR DO JARDIM NO RIO", "O jardim de quem mora no Rio", ["Cada bairro do Rio pede um cuidado diferente. Perto da praia pesam o vento e a maresia. No quintal sombreado, a grama abre falhas. Na varanda, o vaso seca rápido.", "Por isso o orçamento começa pelo lugar. Mande uma foto da área toda, outra de perto do problema e a medida aproximada."])
  + bairros_prioritarios() + locais()
  + servicos("Como podemos ajudar no seu jardim") + FAIXA + lugares("VERDE E PASSEIOS", N["lugares_titulo"], N["lugares"]) + faq(N["faq"], "Perguntas sobre jardinagem")
  + area("Bairros do Rio de Janeiro", "Rio de Janeiro, RJ", zonas()), "Jardim bem cuidado no Rio de Janeiro", tags="jardineiro no Rio de Janeiro, jardineiro RJ, jardineiro perto de mim, empresa de jardinagem RJ, jardineiro para condomínio, jardinagem para empresas, jardinagem para hospitais, jardineiro de cemitério, poda de cerca viva, corte de grama")
for b in B:
    nome_exibicao = b.get("nome_exibicao", b["nome"]); loc = f'{b["prep"]} {nome_exibicao}'; cur = f'{b["prep"]} {b.get("nome_exibicao", b["curto"])}'; msg = f"Olá! Vim pelo site e gostaria de um orçamento de jardinagem {loc}."
    viz = " · ".join(lk(x) if (x := next((y for y in B if y["nome"] == v), None)) else e(v) for v in b["vizinhos"])
    pagina(b["arquivo"], b["titulo"], b["descricao"],
      topo(f'{b.get("nome_exibicao", b["curto"])} · {b["regiao"]}'.upper(), "Jardineiro", loc, b["chamada"], "Consultar atendimento " + cur, msg, b.get("arte") or b["arquivo"][:-5])
      + intro(f"COMO É CUIDAR DO JARDIM {cur}".upper(), b["subtitulo"], b["intro"])
      + guia(b) + frentes("O que combina com o jardim " + cur, b["frentes"]) + servicos("Como podemos ajudar " + cur, b.get("arte")) + lugares("VERDE E PASSEIOS", b["lugares_titulo"], b["lugares"]) + faq(b["faq"], "Perguntas sobre jardineiro " + cur)
      + area(f'{b["curto"]} e bairros vizinhos', nome_exibicao + ", Rio de Janeiro, RJ", "<strong>Perto daqui:</strong> " + viz + '. <a href="index.html#bairros">Ver todos os bairros →</a>'), "Jardim bem cuidado " + cur, nome_exibicao,
      [{"@type": "Service", "name": "Jardineiro " + loc, "provider": {"@id": D+"/#empresa"}, "areaServed": {"@type": "Place", "name": nome_exibicao + ", Rio de Janeiro, RJ"}}], tags=f'jardineiro {loc}, jardinagem {loc}, corte de grama {loc}, poda de cerca viva {loc}, jardineiro RJ')
for s in S:
    msg = f"Olá! Vim pelo site e quero um orçamento de {s['h1'].lower()}."
    pagina(s["arquivo"], s["titulo"], s["descricao"], topo("SERVIÇO DE JARDIM", s["h1"], "no Rio de Janeiro", s["chamada"], "Pedir orçamento", msg, s["id"])
      + '<article class="section artigo">' + "".join(f"<h2>{e(t)}</h2>{ps(l)}" for t, l in s["blocos"]) + "</article>"
      + faq(s["faq"], "Perguntas sobre " + s["h1"].lower()) + servicos("Outros serviços de jardim", pular=s["id"], extra="")
      + area("Bairros do Rio de Janeiro", "Rio de Janeiro, RJ", zonas()), "Jardim bem cuidado no Rio de Janeiro", s["h1"],
      [{"@type": "Service", "name": s["h1"], "provider": {"@id": D+"/#empresa"}, "areaServed": {"@type": "City", "name": "Rio de Janeiro"}}], pai=("Serviços", "index.html#servicos"), tags=f'{s["h1"].lower()}, {s["h1"].lower()} RJ, {s["h1"].lower()} no Rio de Janeiro, jardineiro RJ')
for l in L:
    reg = "".join(f'<li><a href="{y["arquivo"]}"><strong>{e(t)}</strong></a>: {e(x)}</li>' for t, x, n in l["lugares"] for y in B if y["nome"] == n)
    pagina(l["arquivo"], l["titulo"], l["descricao"], topo("ATENDIMENTO NO RIO DE JANEIRO", l["h1"], "no Rio de Janeiro", l["chamada"], l["botao"], l["msg"], l["arte"])
      + '<article class="section artigo">' + "".join(f"<h2>{e(t)}</h2>{ps(x)}" for t, x in l["blocos"]) + "</article>"
      + servicos("O que fazemos no jardim", l["arte"], extra="" if l["arte"] == "hospitais" else HOSPITAIS) + f'<section class="section lugares regioes" id="lugares">{cab("ONDE ATENDEMOS", l["lugares_titulo"])}<ul>{reg}</ul>{AVISO}</section>'
      + faq(l["faq"], "Perguntas sobre " + l["h1"].lower()) + f'<section class="section chamada">{cab("PRÓXIMO PASSO", "Mande as fotos e peça o orçamento")}<p>Diga o bairro, a medida aproximada e o melhor dia.</p>{botao(l["botao"], l["msg"])}</section>',
      "Jardim bem cuidado no Rio de Janeiro", l["h1"], [{"@type": "Service", "name": l["h1"] + " no Rio de Janeiro", "provider": {"@id": D+"/#empresa"}, "areaServed": {"@type": "City", "name": "Rio de Janeiro"}}], pai=("Onde fazemos o serviço", "index.html#locais"), tags=l["tags"])
pagina("contato.html", "Contato | Jardineiro RJ no Rio de Janeiro", f'Fale com o Jardineiro RJ pelo WhatsApp ou telefone {N["telefone"]}. Veja o que mandar para pedir o orçamento do seu jardim no Rio de Janeiro.',
  f"""<section class="section"><p class="eyebrow">CONTATO</p><h1>Fale com o <em>Jardineiro RJ</em></h1><p>Atendimento em bairros do Rio de Janeiro/RJ. Datas e valores são combinados antes de começar.</p>
<div class="contatos"><div><h2>WhatsApp</h2><p>O melhor caminho para mandar fotos e pedir orçamento.</p><p class="numero">{N["telefone"]}</p>{botao("Chamar no WhatsApp", "Olá! Vim pelo site e gostaria de um orçamento de jardinagem.")}</div>
<div><h2>Telefone</h2><p>Para quem prefere explicar por voz.</p><p class="numero">{N["telefone"]}</p><a class="button" href="tel:{TEL}">Ligar agora</a></div>
<div><h2>O que mandar</h2><ul><li>Bairro e tipo de imóvel</li><li>Uma foto da área toda</li><li>Uma foto de perto do problema</li><li>Medida aproximada</li><li>O melhor dia para o serviço</li></ul></div></div></section>"""
  + (AQUI/"formulario.html").read_text("utf-8").replace("DOMINIO", D)
  + area("Bairros do Rio de Janeiro", "Rio de Janeiro, RJ", zonas()), "Jardim bem cuidado no Rio de Janeiro", "Contato", pai=None, raiz="index.html")
msg = "Olá! Li o blog e gostaria de um orçamento de jardinagem."
def posts(l): return '<div class="cards posts">' + "".join(f'<article><div class="arte-box">{arte(p["arquivo"][:-5], N["telefone"])}</div><div><h3>{e(p["h1"])} {e(p["em"])}</h3><p>{e(p["resumo"])}</p><a href="{p["arquivo"]}">Ler o texto →</a></div></article>' for p in l) + "</div>"
pagina("blog.html", "Blog de jardinagem no Rio de Janeiro | Jardineiro RJ", "Dicas de jardinagem para quem mora no Rio: cuidados por estação, plantas para varanda, altura da grama e fotos para pedir orçamento.",
  f'<section class="section services"><p class="eyebrow">BLOG</p><h1>Dicas de jardinagem <em>para quem mora no Rio</em></h1>{posts(P)}</section>', "Jardim bem cuidado no Rio de Janeiro", "Blog", pai=None, raiz="index.html")
for p in P:
    fontes = '<p class="note">Fontes: ' + "; ".join(f'<a href="{e(u)}" rel="noopener">{e(t)}</a>' for t, u in p["fontes"]) + ".</p>" if p["fontes"] else ""
    pagina(p["arquivo"], p["titulo"], p["descricao"], topo(p["rotulo"], p["h1"], p["em"], p["chamada"], "Pedir orçamento", msg, p["arquivo"][:-5])
      + '<article class="section artigo">' + "".join(f"<h2>{e(t)}</h2>{ps(l)}" for t, l in p["blocos"]) + fontes + "</article>"
      + f'<section class="section services">{cab("BLOG", "Leia também")}{posts([x for x in P if x is not p])}</section>', "Jardim bem cuidado no Rio de Janeiro", p["h1"] + " " + p["em"],
      [{"@type": "BlogPosting", "headline": p["h1"] + " " + p["em"], "description": p["descricao"], "datePublished": p["data"], "inLanguage": "pt-BR", "author": {"@id": D+"/#empresa"}, "publisher": {"@id": D+"/#empresa"}, "mainEntityOfPage": D + "/" + p["arquivo"]}], pai=("Blog", "blog.html"), raiz="index.html")
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in feitas) + "</urlset>\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
print(len(feitas), "páginas")
