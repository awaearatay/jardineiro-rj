"""Transforma em WebP leve cada arte que já tem foto em estatico/fotos. Rodar antes do gerar.py.
Usa o Google Chrome e a biblioteca Pillow. Fotos novas: estatico/fotos/<nome>.webp, conforme artes.json."""
import json, pathlib, subprocess, tempfile
from PIL import Image
from artes import AQUI, ARTES, arte
EST = AQUI/"estatico"; (EST/"artes").mkdir(exist_ok=True); FONE = json.loads((AQUI/"negocio.json").read_text("utf-8"))["telefone"]
servicos = [s["id"] for s in json.loads((AQUI/"negocio.json").read_text("utf-8"))["servicos"]] + ["hospitais"]
for nome in ARTES:
    if not (EST/"fotos"/f"{nome}.webp").exists(): continue
    corpo = arte(nome, "" if nome in servicos else FONE, nome in servicos and servicos.index(nome) % 2, True, pronta=False)
    pag = EST/"_arte.html"; pag.write_text(f'<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="style.css"><div style="width:1080px;height:1080px;container-type:inline-size">{corpo}</div>', "utf-8")
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={t}/c", "--virtual-time-budget=3000", "--window-size=1080,1080", f"--screenshot={t}/a.png", pag.as_uri()], check=True, capture_output=True)
        saida = EST/"artes"/f"{nome}.webp"
        Image.open(f"{t}/a.png").convert("RGB").resize((720, 720), Image.LANCZOS).save(saida, quality=50, method=6)
    pag.unlink(); print(saida.name, saida.stat().st_size // 1024, "KB")
