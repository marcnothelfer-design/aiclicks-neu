#!/usr/bin/env python3
"""Persoenliche Video-Seite fuer einen Lead bauen: aiclicks.de/fuer/<slug>/
Aufruf: python3 tools/videoseite.py <config.json> <video.mp4>
config: slug, name, lead (Unterzeile), gruende (Liste, 2-3), vorschlag, og (optional), anrede ("du"|"ihr")
Vorlage ist fuer/lampiero/index.html; Poster wird aus Sekunde 1 des Videos gezogen."""
import json, sys, html, shutil, subprocess, urllib.parse, pathlib
cfg = json.load(open(sys.argv[1], encoding="utf-8")); video = sys.argv[2]
root = pathlib.Path(__file__).resolve().parent.parent
slug, name = cfg["slug"], cfg["name"]; e = html.escape
du = cfg.get("anrede", "ihr") == "du"
dst = root / "fuer" / slug; dst.mkdir(parents=True, exist_ok=True)
shutil.copyfile(video, dst / "video.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cfg.get("poster_sek", 1)), "-i", video, "-frames:v", "1", "-vf", "scale=720:-2", "-q:v", "4", str(dst / "poster.jpg")], check=True)
t = (root / "fuer" / "lampiero" / "index.html").read_text(encoding="utf-8")
head, rest = t.split('<div class="wrap">', 1); style_end = rest.index("<script>")
q = urllib.parse.quote
gruende = "".join(f"<li>{e(g)}</li>" for g in cfg["gruende"])
T = (lambda a, b: a if du else b)
body = f'''<div class="wrap">
  <div class="top"><a href="/"><img src="/logo.svg" alt="AIclicks"></a><span class="tag">Für {e(cfg.get("fuer", name))}</span></div>

  <h1>{T("Dein", "Euer")} Video für <em>{e(name)}</em> ist fertig.</h1>
  <p class="lead">{e(cfg["lead"])}</p>

  <div class="video">
    <video id="v" src="/fuer/{slug}/video.mp4" poster="/fuer/{slug}/poster.jpg" playsinline preload="metadata"></video>
    <button class="play" id="p" aria-label="Video mit Ton abspielen"><span>&#9654; Mit Ton ansehen</span></button>
  </div>
  <p class="note">Gehört {T("dir", "euch")} – auch ohne Auftrag. <a href="/fuer/{slug}/video.mp4" download="{e(name.replace(" ", ""))}_Werbevideo_AIclicks.mp4">Video herunterladen</a></p>

  <h2>Was jetzt möglich ist</h2>
  <ul>{gruende}</ul>

  <div class="gift"><b>Mein Vorschlag:</b> {e(cfg["vorschlag"])}</div>

  <h2>Wenn {T("du", "ihr")} mehr {T("willst", "wollt")}</h2>
  <div class="plans">
    <div class="plan"><div class="p">Starter-Paket · 790 €</div><small>3 Werbeclips (je bis 30 Sek.) mit einem Konzept, in 3–5 Werktagen. Einmalig, kein Abo.</small></div>
    <div class="plan"><div class="p">Growth · 1.790 € / Monat</div><small>8 neue Clips (je bis 30 Sek.) pro Monat, aufgebaut auf dem Gewinner. Monatlich kündbar.</small></div>
  </div>
  <p class="note" style="margin-top:12px">Alle Preise netto, Paketpreise gelten für Videos bis 30 Sekunden. <a href="/#preise">Alle Pakete ansehen</a></p>

  <h2>Wer dahinter steckt</h2>
  <div class="me"><img src="/marc-nothelfer.webp" alt="Marc Nothelfer"><p><b style="color:var(--ink)">Marc Nothelfer, AIclicks</b><br>Ich bewerbe meine eigenen Shops genau mit diesen Videos – eine Amazon-Marke mit über 1,7 Mio. $ Umsatz und einen Shopify-Shop mit 235.000 €. {T("Du sprichst", "Ihr sprecht")} direkt mit mir.</p></div>

  <div class="cta">
    <a class="btn main" href="https://calendly.com/aiclicks/30min">Gespräch buchen (Mo–Fr ab 16 Uhr)</a>
    <a class="btn sec" href="https://wa.me/4915129810072?text={q(f"Hallo Marc, ich habe das Video für {name} gesehen – ")}">Per WhatsApp antworten</a>
    <a class="btn sec" href="mailto:marc@aiclicks.de?subject={q(f"Video für {name}")}">Antwort per Mail</a>
  </div>

  <footer>Video mit KI erstellt · Musterentwurf · AIclicks · Friedrichshafen am Bodensee · <a href="/impressum.html">Impressum</a> · <a href="/datenschutz.html">Datenschutz</a></footer>
</div>
'''
head = head.replace("Ein Video für Lampiero | AIclicks", f"Ein Video für {e(name)} | AIclicks")
head = head.replace("Wir haben ein Werbevideo für Lampiero gebaut", f"{T('Dein', 'Euer')} Werbevideo für {e(name)} ist fertig")
head = head.replace("15 Sekunden, mit euer Rotlicht – fertig für Reels und Stories. Gehört euch, auch ohne Auftrag.", e(cfg.get("og", cfg["lead"])))
head = head.replace("/fuer/lampiero/", f"/fuer/{slug}/")
(dst / "index.html").write_text(head + body + rest[style_end:], encoding="utf-8")
print("ok", f"https://aiclicks.de/fuer/{slug}/")
