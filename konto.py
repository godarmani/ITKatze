# Registrieren und Anmelden mit Google. Die Seite speichert selbst keine Passwörter.
import hmac
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st


# Nachrichten und Fehlversuche, gemeinsam für alle Besucher (nur im Arbeitsspeicher)
@st.cache_resource
def speicher():
    return {"nachrichten": [], "fehler": []}


def geheim(name):
    try:
        return st.secrets.get(name)
    except FileNotFoundError:
        return None


def eingerichtet():
    return geheim("auth") is not None


def angemeldet():
    return eingerichtet() and st.user.is_logged_in


def ist_admin():
    if st.session_state.get("admin"):
        return True
    return (angemeldet() and st.user.get("email_verified") is True
            and st.user.get("email") == geheim("admin_email"))


def admin_anmeldung():
    passwort = geheim("admin_passwort")
    with st.expander("👑 Admin-Anmeldung"):
        if not passwort or len(str(passwort)) < 12:
            st.info("Noch nicht eingerichtet.")
            return
        with st.form("admin_form", clear_on_submit=True):
            eingabe = st.text_input("Admin-Passwort", type="password", max_chars=100)
            los = st.form_submit_button("Anmelden")
        if not los:
            return
        # Höchstens 5 falsche Versuche in 10 Minuten, egal von wem
        fehler = speicher()["fehler"]
        fehler[:] = [t for t in fehler if time.time() - t < 600]
        if len(fehler) >= 5:
            st.error("Zu viele Versuche. Bitte in 10 Minuten noch einmal.")
        elif hmac.compare_digest(eingabe.encode(), str(passwort).encode()):
            st.session_state.admin = True
            st.rerun()
        else:
            fehler.append(time.time())
            st.error("Falsches Passwort.")


def admin_bereich():
    st.subheader("👑 Willkommen, Katzenkönig Armani!")
    st.write("Eure Majestät, die Untertanen haben geschrieben. Miau! 😼")
    nachrichten = speicher()["nachrichten"]
    st.write(f"📬 {len(nachrichten)} Nachrichten")
    st.caption("Achtung: Sie werden gelöscht, wenn die Seite neu startet.")
    for zeit, text in reversed(nachrichten):
        with st.container(border=True):
            st.caption(zeit)
            st.text(text)
    if st.session_state.get("admin"):
        st.button("Admin abmelden", on_click=lambda: st.session_state.pop("admin", None))


def nachricht_formular():
    st.caption("Schreib bitte keine privaten Daten hinein.")
    with st.form("nachricht", clear_on_submit=True):
        text = st.text_area("Deine Nachricht", max_chars=1000)
        los = st.form_submit_button("Abschicken")
    if los and text.strip():
        nachrichten = speicher()["nachrichten"]
        zeit = datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y %H:%M")
        nachrichten.append((zeit, text.strip()))
        del nachrichten[:-200]
        st.success("Danke! Deine Nachricht ist angekommen. 🐾")


def konto_seite():
    st.header("🔐 Mein Konto")
    if not eingerichtet():
        if "name" in st.session_state:
            st.success(f"Hallo {st.session_state.name}! 😺 Du bist angemeldet.")
            st.button("Abmelden", key="spitz_ab", on_click=lambda: st.session_state.pop("name", None))
        else:
            st.write("Gib dir einen Spitznamen. Du brauchst kein Passwort und keine E-Mail. 🐾")
            with st.form("konto_anmeldung"):
                spitzname = st.text_input("Dein Spitzname (nicht dein echter Name)", max_chars=20)
                los = st.form_submit_button("Los geht's")
            if los and spitzname.strip():
                st.session_state.name = spitzname.strip()
                st.rerun()
    elif not st.user.is_logged_in:
        st.write("Neu hier? Beim ersten Mal wirst du automatisch registriert.")
        st.button("Mit Google registrieren / anmelden", on_click=st.login)
    else:
        st.success(f"Hallo {st.user.get('given_name', '')}! 😺")
        st.button("Abmelden", on_click=st.logout)
    if ist_admin():
        admin_bereich()
