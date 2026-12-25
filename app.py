import random

import streamlit as st

from befehle import KATEGORIEN, befehle
from editor import editor_seite
from notizen import notizen_seite, schnellnotiz
from uebersetzer import uebersetzer_seite
from english import english_seite
from konto import admin_anmeldung, angemeldet, eingerichtet, ist_admin, konto_seite, nachricht_formular
from spiele import spiele_seite
from themen import THEMEN_SEITEN, lern_ecke, mini_quiz, spickzettel
from fragen import THEMEN, alle_fragen
from level import level_seite

st.set_page_config(page_title="ArmaniKatze", page_icon="😺", layout="wide")
st.title("ArmaniKatze 🐱")

# Hier kommt der Link zu deinem Google-Formular zwischen die Anführungszeichen
FORMULAR = ""

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #fde2ec, #fef6da, #e0f2fe, #f3e8ff);}
[data-testid="stSidebar"] {background: linear-gradient(180deg, #f3e8ff, #fce7f3);}
[data-testid="stSidebar"] * {color: #4c1d95;}
[data-testid="stHeader"] {background: transparent;}
[data-testid="stColumn"]:has(.st-key-seite_rechts) {position: sticky; top: 60px; align-self: flex-start; max-height: 90vh; overflow-y: auto;}
[data-testid="stMainBlockContainer"] {padding-left: 3rem; padding-right: 2rem;}
[data-testid="stSidebar"] [role="radiogroup"] {gap: 8px; width: 100%;}
[data-testid="stSidebar"] [role="radiogroup"] label {width: 100%; padding: 10px 14px; border-radius: 12px; background: rgba(255,255,255,0.5);}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {background: #ddd6fe;}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background: #8b5cf6;}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) * {color: white;}
[data-testid="stSidebar"] [role="radiogroup"] label [data-testid="stMarkdownContainer"] + div, [data-testid="stSidebar"] [role="radiogroup"] label div:has(> [data-testid="stMarkdownContainer"]) > div:first-child:not([data-testid]) {display: none;}
h1 {color: #8b5cf6 !important; font-size: 48px !important;}
[data-testid="stSidebar"] :is(div:has([role="radiogroup"]), [role="radiogroup"] > *) {width: 100% !important;}
.katze {position: fixed; top: -60px; font-size: 40px; pointer-events: none; animation: fallen 6s linear infinite;}
@keyframes fallen {to {top: 110vh;}}
</style>
<div class="katze" style="left: 30%">🐱</div>
<div class="katze" style="left: 60%; animation-delay: 2s">😺</div>
<div class="katze" style="left: 85%; animation-delay: 4s">😻</div>
""", unsafe_allow_html=True)

# Das Menü links
seite = st.sidebar.radio("Menü", [
    "🏠 Start",
    "🏆 Level",
    "💻 Üben",
    "📒 Mein Plan",
    "🔤 Übersetzer",
    "🐍 Python",
    "🌐 Netzwerke",
    "🐧 Linux",
    "🪟 Windows",
    "🔒 Cybersecurity",
    "🖥️ Hardware",
    "🇬🇧 IT-English",
    "🎮 Spiel",
    "🕹️ Zu zweit",
    "💬 Schreib mir",
    "🔐 Mein Konto",
    "👤 Über diese Seite",
])


# Eine Funktion: So sieht jede Erklärung gleich aus
def erklaerung(titel, vergleich1, vergleich2, code, achten):
    with st.expander(titel):
        st.write(vergleich1)
        st.write(vergleich2)
        st.subheader("So tippst du es")
        st.code(code)
        st.subheader("Darauf achten")
        for punkt in achten:
            st.write("- " + punkt)


# Für Üben und Mein Plan muss man angemeldet sein
def darf_rein(wofuer):
    if angemeldet() or (not eingerichtet() and "name" in st.session_state):
        return True
    if eingerichtet():
        st.info(f"Registriere dich kurz, um {wofuer} zu können.")
        konto_seite()
        return False
    st.subheader(f"😺 Kurz anmelden, dann kannst du {wofuer}")
    with st.form("anmeldung"):
        spitzname = st.text_input("Dein Spitzname (nicht dein echter Name)", max_chars=20)
        los = st.form_submit_button("Los geht's")
    if los and spitzname.strip():
        st.session_state.name = spitzname.strip()
        st.rerun()
    return False


# Links der Inhalt, rechts die Lern-Ecke (auf der Level-Seite sitzt dort die Katze)
if seite == "🏆 Level":
    haupt = st.container()
else:
    haupt, rechts = st.columns([5, 2], gap="medium")
    with rechts:
        with st.container(key="seite_rechts"):
            tab_lernen, tab_notiz, tab_codes = st.tabs(["📚 Lernen", "📝 Notiz", "💻 Codes"])
            with tab_lernen:
                lern_ecke()
            with tab_notiz:
                if angemeldet() or (not eingerichtet() and "name" in st.session_state):
                    schnellnotiz(st.user.get("email") if angemeldet() else st.session_state.name)
                else:
                    st.write("Für persönliche Notizen kurz anmelden: links auf **📒 Mein Plan**. 😺")
            with tab_codes:
                spickzettel()

with haupt:
    if seite == "🏠 Start":
        # Begrüßung: Den Text kannst du selbst ändern
        with st.container(border=True):
            st.subheader("👑 Hallo, ich bin Katzenkönig Armani")
            st.write("Herrscher über alle Tastaturen, Beschützer der Leckerlis und offizieller Feind aller Computerviren. 😼")
            st.write("Ich lerne selbst IT und weiß, wie verwirrend der Anfang sein kann. 😺")
            st.write("**Meine Absicht:** IT so erklären, dass es wirklich jeder versteht, "
                     "mit Vergleichen aus dem Alltag, Spielen und Katzen. 🐾")
            st.write("**Mein Wunsch:** Trau dich, probier es aus und gib nicht auf.")
            st.markdown("### 🍀 Viel Glück euch allen! 💕")
        st.subheader("🗺️ Dein Lernweg")
        st.write("1. **🖥️ Hardware:** Woraus besteht ein PC?")
        st.write("2. **🪟 Windows** und **🐧 Linux:** Wie bedient man ihn?")
        st.write("3. **🌐 Netzwerke:** Wie reden PCs miteinander?")
        st.write("4. **🐍 Python** und **🏆 Level:** Selber programmieren, Stufe für Stufe.")
        st.write("5. **💻 Üben:** Deinen Code ausprobieren.")
        st.write("6. **🔒 Cybersecurity:** Alles schützen.")
        st.info("Spielen geht auch: **🎮 Spiel** allein oder **🕹️ Zu zweit** 💕")
        st.markdown('<div style="text-align:center; font-size:34px; padding:24px 0;">'
                    '🌸 💕 <span style="display:inline-block; font-size:58px; color:#a855f7; '
                    'text-shadow:0 0 14px #f9a8d4;">✝&#xFE0E;</span> 💕 🌸</div>', unsafe_allow_html=True)

    elif seite == "🏆 Level":
        level_seite()

    elif seite == "💻 Üben":
        if darf_rein("Python benutzen"):
            editor_seite()

    elif seite == "📒 Mein Plan":
        if darf_rein("deinen Plan speichern"):
            notizen_seite(st.user.get("email") if angemeldet() else st.session_state.name)

    elif seite == "🔐 Mein Konto":
        konto_seite()
        if not ist_admin():
            admin_anmeldung()

    elif seite == "🇬🇧 IT-English":
        english_seite()

    elif seite == "🔤 Übersetzer":
        uebersetzer_seite()

    elif seite == "💬 Schreib mir":
        st.header("💬 Schreib mir")
        st.write("Deine Meinung, eine Frage oder ein Verbesserungsvorschlag? Ich freue mich! 🐾")
        if FORMULAR:
            st.iframe(FORMULAR, height=700)
        else:
            nachricht_formular()

    elif seite == "🐍 Python":
        st.header("Python")
        kategorie = st.selectbox("Kategorie", list(KATEGORIEN))
        suche = st.text_input("🔍 Befehl suchen (z. B. print)")
        for name, v1, v2, code, achten in befehle(kategorie):
            if suche.lower() in name.lower():
                erklaerung(name, v1, v2, code, [achten])

    elif seite == "🕹️ Zu zweit":
        spiele_seite()

    elif seite == "🎮 Spiel":
        st.header("Spiel: 20 Fragen, am Ende eine Note")

        sammlung = alle_fragen()
        st.write(f"In der Sammlung sind {len(sammlung)} Fragen.")
        thema = st.selectbox("Thema", ["Alles gemischt"] + list(THEMEN))

        if st.button("▶️ Neues Spiel starten"):
            passend = [f for f in sammlung if thema in ("Alles gemischt", f["thema"])]
            runde = random.sample(passend, 20)
            for f in runde:
                random.shuffle(f["antworten"])
            st.session_state.runde = runde
            st.session_state.spiel_nr = st.session_state.get("spiel_nr", 0) + 1
            st.session_state.fertig = False

        if "runde" in st.session_state:
            runde = st.session_state.runde
            nr = st.session_state.spiel_nr

            # In einem Formular wird erst beim Abgeben ausgewertet
            with st.form(f"spiel{nr}"):
                gewaehlt = []
                for i, f in enumerate(runde):
                    gewaehlt.append(st.radio(f"**{i + 1}.** {f['frage']}", f["antworten"],
                                             index=None, key=f"{nr}-{i}"))
                if st.form_submit_button("Abgeben und Note sehen"):
                    st.session_state.fertig = True

            if st.session_state.fertig:
                punkte = sum(1 for f, a in zip(runde, gewaehlt) if a == f["richtig"])
                prozent = punkte * 5
                if prozent >= 92:
                    note = "1 (sehr gut)"
                elif prozent >= 81:
                    note = "2 (gut)"
                elif prozent >= 67:
                    note = "3 (befriedigend)"
                elif prozent >= 50:
                    note = "4 (ausreichend)"
                elif prozent >= 30:
                    note = "5 (mangelhaft)"
                else:
                    note = "6 (ungenügend)"

                # Bestes Ergebnis merken (jede Runde zählt nur beim ersten Abgeben)
                if st.session_state.get("gewertet") != nr:
                    st.session_state.gewertet = nr
                    st.session_state.beste = max(punkte, st.session_state.get("beste", 0))

                st.subheader(f"Deine Note: {note}")
                links, rechts = st.columns(2)
                links.metric("Punkte", f"{punkte} von 20")
                rechts.metric("Dein bestes Ergebnis", f"{st.session_state.beste} von 20")

                # Extra Bereich: nur die falschen Fragen
                falsche = [(i, f, a) for i, (f, a) in enumerate(zip(runde, gewaehlt))
                           if a != f["richtig"]]
                st.divider()
                if falsche:
                    st.subheader(f"❌ Deine falschen Fragen ({len(falsche)})")
                    for i, f, a in falsche:
                        with st.container(border=True):
                            st.write(f"**{i + 1}.** {f['frage']}")
                            st.write(f"Deine Antwort: {a or 'keine'}")
                            st.success(f"Richtig ist: {f['richtig']}")
                else:
                    st.success("🎉 Alles richtig, keine falschen Fragen!")

    elif seite == "👤 Über diese Seite":
        st.write("Gemacht von Katzenkönig Armani 👑😺")
        st.write("Seine Majestät duldet keine Viren, nur Katzen.")
        st.write("Hier wird alles so erklärt, dass es jeder versteht.")

    elif seite in THEMEN_SEITEN:
        st.header(seite)
        for titel, v1, v2, befehl, achten in THEMEN_SEITEN[seite]:
            erklaerung(titel, v1, v2, befehl, [achten])
    mini_quiz(seite)
