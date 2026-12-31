"""Junta os lotes de texto (lotes/*.txt) em bairros.json. Confere cada lugar na ficha do mapa aberto (OpenStreetMap)."""
import json,pathlib,re,sys,unicodedata,urllib.parse
A=pathlib.Path(__file__).parent; J=A.parent/"bairros.json"; B=json.loads(J.read_text("utf-8")); F=json.loads((A/"fichas.json").read_text("utf-8")); por={b["nome"]:b for b in B}; av=[]
sl=lambda t:re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFKD",t).encode("ascii","ignore").decode().lower()).strip("-")
NOMES={"Freguesia (Jacarepaguá)":"Freguesia"}
for f in sorted(A.glob("lote*.txt")):
    for blo in f.read_text("utf-8").split("\n# "):
        L=[x for x in blo.lstrip("# ").splitlines() if x.strip()]; n,c,p,r,a=L[0].split("|"); d=F[n]
        b={"nome":n,"curto":c,"prep":p,"regiao":r,"arquivo":f"jardineiro-{sl(n)}.html","arte":a,"intro":[],"lugares_titulo":f"Praças, ruas e áreas verdes {p} {c}","lugares":[],"frentes":[],"faq":[]}
        ok=set(d["verde"])|set(d["praca"])|set(d["ruas"])|set(d["agua"])
        for l in L[1:]:
            k,v=l[0],l[2:]
            if k in "TDCS": b[{"T":"titulo","D":"descricao","C":"chamada","S":"subtitulo"}[k]]=v
            elif k=="P": b["intro"].append(v)
            elif k=="G": b["lugares"].append({"titulo":v,"itens":[]})
            elif k=="-":
                m,t=v.split(": ",1)
                if m not in ok: av.append((n,m))
                b["lugares"][-1]["itens"].append({"nome":m,"texto":t,"fonte":"https://www.openstreetmap.org/search?query="+urllib.parse.quote(f"{m}, {n}, Rio de Janeiro")})
            elif k=="F": b["frentes"].append(v.split("|"))
            elif k=="Q": b["faq"].append(v.split("|"))
            elif k=="B": b.setdefault("blocos",[]).append([v,[]])
            elif k=="t": b["blocos"][-1][1].append(v)
            elif k=="X": b.setdefault("fontes",[]).append(v.split("|"))
            else: sys.exit("linha estranha: "+l)
        assert len(b["intro"])==2 and len(b["frentes"])==3 and len(b["faq"])>=3 and sum(len(g["itens"]) for g in b["lugares"])>=3,n
        b["vizinhos"]=[NOMES.get(x,x) for x in d["viz"][:5]]; por[n]=b
# reforco*.txt: conteúdo a mais para páginas que já existem (B, t, Q e X, como nos lotes)
for f in sorted(A.glob("reforco*.txt")):
    for blo in f.read_text("utf-8").split("\n# "):
        L=[x for x in blo.lstrip("# ").splitlines() if x.strip()]; b=por[L[0]]; b["blocos"]=[]; b["fontes"]=[]
        for l in L[1:]:
            k,v=l[0],l[2:]
            if k=="B": b["blocos"].append([v,[]])
            elif k=="t": b["blocos"][-1][1].append(v)
            elif k=="Q": b["faq"]=[q for q in b["faq"] if q[0]!=v.split("|")[0]]+[v.split("|")]
            elif k=="X": b["fontes"].append(v.split("|"))
            else: sys.exit("linha estranha: "+l)
J.write_text(json.dumps(list(por.values()),ensure_ascii=False,indent=1),"utf-8")
print(len(por),"bairros; nomes fora da ficha:",av)
