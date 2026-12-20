#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Erzeugt alle Audiodateien für die QR-Spuren (Anrufe, Memos, Funk).
  python _bau/audio.py            alle Fälle
  python _bau/audio.py 01         nur Fall 01
  python _bau/audio.py 01 03      mehrere Fälle

Jede Code-Definition mit "audio" bekommt <slug>/audio/<nr>.mp3,
optional durch einen Klangfilter geschickt (Telefon, Diktiergerät, Funk).

edge-tts bricht gelegentlich mit "ConnectionClosedBeforeAudio" ab (Rate-Limit
oder Voice-Störung). Deshalb: Retry mit Pausen, Ersatzstimme aus derselben
Sprache, und ein Fehlschlag stoppt nicht den ganzen Lauf.
"""
import sys, asyncio, subprocess, pathlib, importlib.util, shutil, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASEDIR = pathlib.Path(__file__).resolve().parent / "cases"

FILTER = {
    # alter Anrufbeantworter / Telefonleitung
    "telefon": "highpass=f=340,lowpass=f=3300,acompressor=threshold=0.08:ratio=5:attack=8:release=120,volume=1.9",
    # Diktiergerät / Kassette
    "diktier": "highpass=f=180,lowpass=f=5600,volume=1.5",
    # Sprachnotiz am Handy (klar, aber komprimiert)
    "memo": "highpass=f=110,lowpass=f=7800,volume=1.35",
    # Polizeifunk
    "funk": "highpass=f=420,lowpass=f=2700,acompressor=threshold=0.06:ratio=6,volume=2.2",
    # Saal / Telefon 1970er
    "amt": "highpass=f=300,lowpass=f=3200,volume=1.7",
    None: None,
}

# Ersatzstimmen, falls eine Stimme auf dem Dienst dauerhaft streikt
SPARE = {
    "de-DE-ChristophNeural": "de-DE-ConradNeural",
    "de-DE-TanjaNeural": "de-DE-KatjaNeural",
    "de-DE-JanNeural": "de-DE-ConradNeural",
    "de-DE-JonasNeural": "de-DE-KillianNeural",
    "de-DE-KatjaNeural": "de-DE-AmalaNeural",
    "de-DE-ConradNeural": "de-DE-BerndNeural",
}

async def synth(text, voice, rate, pitch, out):
    import edge_tts
    kw = {}
    if rate:  kw["rate"] = rate
    if pitch: kw["pitch"] = pitch
    com = edge_tts.Communicate(text, voice, **kw)
    await com.save(str(out))
    if not out.exists() or out.stat().st_size < 2000:
        raise RuntimeError("leere Audiodatei")

def speak(text, voice, rate, pitch, out, tries=4):
    """Synthese mit Retry und Ersatzstimme. Gibt die benutzte Stimme zurück."""
    voices = [voice]
    if SPARE.get(voice):
        voices.append(SPARE[voice])
    last = None
    for v in voices:
        for i in range(tries):
            try:
                out.unlink(missing_ok=True)
                asyncio.run(synth(text, v, rate, pitch, out))
                return v
            except Exception as e:
                last = e
                time.sleep(2 + 3 * i)
    raise last

def ffmpeg(inp, outp, flt):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(inp),
           "-af", flt, "-codec:a", "libmp3lame", "-q:a", "4", str(outp)]
    subprocess.run(cmd, check=True)

def load(only=None):
    cases = []
    for f in sorted(CASEDIR.glob("*.py")):
        if f.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location("case_" + f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if only and mod.CASE["nr"] not in only:
            continue
        cases.append(mod.CASE)
    return cases

def main():
    only = set(sys.argv[1:]) or None
    if shutil.which("ffmpeg") is None:
        print("! ffmpeg nicht gefunden — Audio wird ohne Filter geschrieben")
    fails = []
    for case in load(only):
        adir = ROOT / case["slug"] / "audio"
        adir.mkdir(parents=True, exist_ok=True)
        for f in adir.glob("_*_raw.mp3"):
            f.unlink(missing_ok=True)
        for c in case["codes"]:
            a = c.get("audio")
            if not a:
                continue
            out = adir / f'{c["nr"]}.mp3'
            tmp = adir / f'_{c["nr"]}_raw.mp3'
            voice = a.get("voice", "de-DE-TanjaNeural")
            try:
                used = speak(a["text"], voice, a.get("rate"), a.get("pitch"), tmp)
                flt = FILTER.get(a.get("filter"))
                if flt and shutil.which("ffmpeg"):
                    ffmpeg(tmp, out, flt)
                    tmp.unlink(missing_ok=True)
                else:
                    tmp.replace(out)
                note = "" if used == voice else f"  (Ersatz: {used})"
                print(f'  ok  {case["nr"]}/{c["nr"]}  {used:<24} {out.stat().st_size:>7} B{note}')
            except Exception as e:
                fails.append((case["nr"], c["nr"], type(e).__name__))
                tmp.unlink(missing_ok=True)
                print(f'  !!  {case["nr"]}/{c["nr"]}  FEHLER: {type(e).__name__}: {e}')
            time.sleep(0.8)
    if fails:
        print("\nFehlgeschlagen:", ", ".join(f'{c}/{n}' for c, n, _ in fails))
        sys.exit(1)
    print("\nAlle Audiodateien erzeugt.")

if __name__ == "__main__":
    main()
