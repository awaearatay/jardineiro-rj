"""Artes dos boxes, em HTML e CSS. A foto entra sozinha quando existe estatico/fotos/<nome>.webp;
sem ela, aparece o espaço reservado com a cena prevista."""
import html, json, pathlib, urllib.parse
AQUI = pathlib.Path(__file__).parent; ARTES = json.loads((AQUI/"artes.json").read_text("utf-8")); e = html.escape
FOLHAS = '<svg viewBox="0 0 60 44" aria-hidden="true"><path d="M58 40C40 44 12 36 2 12c24 0 46 8 56 28Z" fill="#a8f01a"/><path d="M58 34C40 26 34 14 38 1c14 6 22 18 20 33Z" fill="#7ccb2f"/></svg>'
CAMERA = '<svg viewBox="0 0 48 40" aria-hidden="true"><path d="M5 9h9l4-6h12l4 6h9q3 0 3 3v22q0 3-3 3H5q-3 0-3-3V12q0-3 3-3Z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/><circle cx="24" cy="22" r="8" fill="none" stroke="currentColor" stroke-width="3"/></svg>'
def arte(nome, fone="", espelhada=False, prioridade=False, pronta=True):
    a = ARTES[nome]; carga = "fetchpriority=high" if prioridade else "loading=lazy"
    if pronta and (AQUI/"estatico/artes"/f"{nome}.webp").exists():
        return f'<img class="arte-pronta" src="artes/{nome}.webp" width="720" height="720" alt="{e(a["alt"])}. {e(a["frase"])} {e(a["destaque"])}" {carga}>'
    if (AQUI/"estatico/fotos"/f"{nome}.webp").exists():
        foto = f'<img src="fotos/{nome}.webp" width="1200" height="1000" alt="{e(a["alt"])}" {carga} style="object-position:{a.get("foco", "50% 40%")}">'
    else: foto = f'<div class="vaga">{CAMERA}<b>Espaço da foto</b><span>{e(a["alt"])}</span></div>'
    tam = f' style="--tam:{a["tam"]}"' if "tam" in a else ""
    rodape = f'<p class="arte-fone">{e(fone)}</p>' if fone else ""
    return f'<div class="arte{" espelhada" if espelhada else ""}"><div class="arte-foto">{foto}</div><div class="arte-topo"><p class="arte-marca">{FOLHAS}<span>JARDINEIRO RJ</span>{FOLHAS}</p><p class="arte-frase"{tam}>{e(a["frase"])} <b>{e(a["destaque"])}</b></p></div>{rodape}</div>'
