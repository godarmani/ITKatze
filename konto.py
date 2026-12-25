# Registrieren und Anmelden mit Google. Die Seite speichert selbst keine Passwörter.
import streamlit as st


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
    return (angemeldet() and st.user.get("email_verified") is True
            and st.user.get("email") == geheim("admin_email"))


def konto_seite():
    st.header("🔐 Mein Konto")
    if not eingerichtet():
        st.info("Die Anmeldung kommt bald.")
    elif not st.user.is_logged_in:
        st.write("Neu hier? Beim ersten Mal wirst du automatisch registriert.")
        st.button("Mit Google registrieren / anmelden", on_click=st.login)
    else:
        st.success(f"Hallo {st.user.get('given_name', '')}! 😺")
        if ist_admin():
            st.subheader("👑 Admin")
            st.link_button("📬 Nachrichten ansehen (Google Formulare)", "https://forms.google.com")
        st.button("Abmelden", on_click=st.logout)
