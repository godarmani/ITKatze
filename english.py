# IT-English: 20 Lektionen zu je etwa einer Stunde
import html
import random

import streamlit as st

from english_daten import HILFEN, LEKTIONEN

PLAN = [("10 Min", "Wörter lesen, anhören, laut nachsprechen"), ("10 Min", "Sätze anhören und nachsprechen"),
        ("10 Min", "Dialog zweimal laut lesen, am besten zu zweit"), ("10 Min", "Quiz"),
        ("10 Min", "Wörter selber tippen"), ("10 Min", "Schreibaufgabe und laut vorlesen")]


def lektionen():
    liste = []
    for zeile in LEKTIONEN.strip().split("\n"):
        titel, woerter, saetze, dialog, aufgabe = zeile.split("|")
        paare = lambda text: [tuple(p.split("=", 1)) for p in text.split(";")]
        liste.append(dict(titel=titel, woerter=paare(woerter), saetze=paare(saetze),
                          dialog=dialog.split("/"), aufgabe=aufgabe))
    return liste


def vorlesen(paare):
    """Knöpfe, die Englisch mit der Stimme des Browsers vorlesen."""
    knoepfe = "".join(
        f'<button data-t="{html.escape(en, quote=True)}">🔊 <b>{html.escape(en)}</b> · {html.escape(de)}</button>'
        for en, de in paare)
    st.iframe("""<style>body{margin:0;font-family:sans-serif}button{display:block;width:100%;text-align:left;margin:0 0 6px;
padding:9px 12px;border:1px solid #ddd6fe;border-radius:10px;background:#faf5ff;cursor:pointer;font-size:14px}</style>"""
              + knoepfe + """<script>document.querySelectorAll('button').forEach(b=>b.onclick=()=>{
speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(b.dataset.t);u.lang='en-GB';u.rate=0.85;speechSynthesis.speak(u);});</script>""",
              height=min(46 * len(paare) + 10, 480))


def english_seite():
    st.header("🇬🇧 IT-English in 20 Stunden")
    alle = lektionen()
    fertig = st.session_state.setdefault("english_fertig", set())
    st.progress(len(fertig) / len(alle), text=f"{len(fertig)} von {len(alle)} Stunden geschafft")
    namen = [f"Stunde {i}: {l['titel']}" for i, l in enumerate(alle, 1)]
    nr = namen.index(st.selectbox("Deine Stunde", namen))
    l = alle[nr]

    with st.expander("⏱️ So nutzt du die Stunde"):
        for zeit, was in PLAN:
            st.write(f"- **{zeit}:** {was}")

    woerter, saetze, dialog, quiz, tippen, schreiben, hilfe = st.tabs(
        ["📚 Wörter", "💬 Sätze", "🎭 Dialog", "🧩 Quiz", "⌨️ Tippen", "✍️ Schreiben", "🆘 Hilfe"])
    with woerter:
        vorlesen(l["woerter"])
    with saetze:
        vorlesen(l["saetze"])
    with dialog:
        for zeile in l["dialog"]:
            st.write(zeile)
    with quiz:
        zufall = random.Random(nr)
        for i, (en, de) in enumerate(zufall.sample(l["woerter"], 6)):
            falsch = zufall.sample([d for _, d in l["woerter"] if d != de], 2)
            wahl = st.radio(f"Was heißt **{en}**?", zufall.sample([de] + falsch, 3), index=None, key=f"en{nr}q{i}")
            if wahl:
                st.success("Richtig! 😺") if wahl == de else st.error(f"Richtig ist: {de}")
    with tippen:
        st.write("Schreib das englische Wort:")
        for i, (en, de) in enumerate(l["woerter"]):
            text = st.text_input(de, key=f"en{nr}t{i}").strip().lower()
            if text:
                if text in (en.lower(), en.lower().removeprefix("to ")):
                    st.success("Richtig! 😺")
                else:
                    st.error(f"Noch nicht. Richtig: {en}")
    with schreiben:
        st.write(f"**Aufgabe:** {l['aufgabe']}")
        st.text_area("Dein Text (wird nicht gespeichert)", key=f"en{nr}s", height=180)
        st.caption("Tipp: Benutz mindestens 5 Wörter aus dieser Stunde.")
    with hilfe:
        for gruppe, links in HILFEN:
            st.subheader(gruppe)
            for name, adresse in links:
                st.markdown(f"- [{name}]({adresse})")

    if nr in fertig:
        st.success("Diese Stunde hast du geschafft! 🎉")
    else:
        st.button("✅ Stunde geschafft", on_click=fertig.add, args=(nr,))
