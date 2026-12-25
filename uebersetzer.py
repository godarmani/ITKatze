# Code-Übersetzer: erklärt Code Zeile für Zeile auf Deutsch (ohne KI, der Code wird nicht ausgeführt und nicht gespeichert)
import ast
import io
import tokenize

import streamlit as st

from befehle import KATEGORIEN, befehle

# Wo benutzt man es, und wo im Programm steht es meistens?
WO = {
    "print": ("Meldungen anzeigen und Fehler suchen", "überall, oft um Ergebnisse zu prüfen"),
    "input": ("Programme, die etwas vom Benutzer wissen wollen", "am Anfang oder in einer Schleife"),
    "if": ("Login, Altersprüfung, Spielregeln", "überall, wo entschieden wird"),
    "elif": ("Noten, Menüs mit mehreren Fällen", "direkt nach einem if"),
    "else": ("der Plan B", "am Ende einer if-Kette"),
    "for": ("Listen abarbeiten, z. B. alle Dateien oder Benutzer", "nach dem Vorbereiten der Liste"),
    "while": ("Spiele und Menüs, die weiterlaufen", "als Hauptschleife"),
    "def": ("Code, den man mehrmals braucht", "oben in der Datei, unter den imports"),
    "return": ("Ergebnisse aus Funktionen", "am Ende einer Funktion"),
    "class": ("größere Programme, z. B. Spielfiguren oder Kunden", "oben oder in eigenen Dateien"),
    "import": ("fertige Werkzeuge holen", "ganz oben in der Datei"),
    "from": ("einzelne Werkzeuge holen", "ganz oben in der Datei"),
    "try": ("Eingaben, Dateien, Internet: alles, was schiefgehen kann", "um die gefährliche Zeile herum"),
    "except": ("Fehlermeldungen freundlich abfangen", "direkt nach try"),
    "with": ("Dateien und Verbindungen", "beim Öffnen von Dateien"),
    "open": ("Speichern und Laden", "beim Start oder beim Speichern"),
    "len": ("Passwortlänge prüfen, Elemente zählen", "oft in if oder for"),
    "range": ("etwas eine bestimmte Anzahl wiederholen", "in for-Schleifen"),
    "int": ("Zahlen aus Eingaben machen", "direkt um input() herum"),
    "str": ("Zahlen mit Text verbinden", "vor print oder beim Speichern"),
}
TERMINAL = {
    "ls": ("zeigt, was im Ordner liegt", "Linux und Mac", "-a zeigt Verstecktes"),
    "cd": ("wechselt den Ordner", "jedes Terminal", "Leerzeichen im Namen in Anführungszeichen"),
    "pwd": ("zeigt, wo du bist", "Linux und Mac", "gut vor dem Löschen"),
    "mkdir": ("legt einen Ordner an", "jedes Terminal", "Leerzeichen vermeiden"),
    "rm": ("löscht endgültig", "Linux und Mac", "GEFÄHRLICH: kein Papierkorb, besonders mit -rf"),
    "cp": ("kopiert", "Linux und Mac", "kann überschreiben"),
    "mv": ("verschiebt oder benennt um", "Linux und Mac", "kann überschreiben"),
    "cat": ("zeigt den Inhalt einer Datei", "Linux und Mac", "für lange Dateien 'less'"),
    "grep": ("sucht Text", "beim Durchsuchen von Log-Dateien", "-i ignoriert Groß und Klein"),
    "chmod": ("ändert Rechte", "auf Linux-Servern", "nicht 777 vergeben"),
    "sudo": ("führt als Administrator aus", "Installationen und Systemänderungen", "nur, wenn du den Befehl verstehst"),
    "apt": ("installiert Programme", "Debian und Ubuntu", "vorher 'apt update'"),
    "ping": ("prüft, ob ein Rechner antwortet", "Fehlersuche im Netzwerk", "manche antworten absichtlich nicht"),
    "ipconfig": ("zeigt die Netzwerk-Einstellungen", "Windows", "Ergebnisse nicht öffentlich posten"),
    "tracert": ("zeigt den Weg der Pakete", "Windows, Fehlersuche", "Sternchen heißt: keine Antwort"),
    "nslookup": ("fragt das DNS", "Fehlersuche bei Webseiten", "braucht einen Namen dahinter"),
    "pip": ("installiert Python-Pakete", "im Projekt-Terminal", "nur bekannte Pakete installieren"),
    "streamlit": ("startet eine Streamlit-Webseite", "im Projektordner", "stoppen mit control + C"),
    "python": ("startet ein Python-Programm", "jedes Terminal", "Dateiname mit .py"),
    "git": ("verwaltet Versionen deines Codes", "in jedem Programmier-Team", "keine Passwörter committen"),
}
BEISPIEL = 'name = input("Wie heißt du? ")\nif len(name) > 3:\n    print("Hallo " + name)'


@st.cache_data
def wissen():
    alles = {}
    for kategorie in KATEGORIEN:
        for name, v1, v2, _, achten in befehle(kategorie):
            alles.setdefault(name, (v1, achten))
    return alles


def woerter_pro_zeile(code):
    """Bekannte Befehle je Zeile finden. Text in Anführungszeichen und Kommentare zählen nicht."""
    bekannt, zeilen = wissen(), {}
    tokens = [t for t in tokenize.generate_tokens(io.StringIO(code).readline) if t.type in (tokenize.NAME, tokenize.OP)]
    for i, t in enumerate(tokens):
        if t.type != tokenize.NAME:
            continue
        name = t.string
        if i >= 2 and tokens[i - 1].string == ".":
            lang = f"{tokens[i - 2].string}.{name}"
            name = lang if lang in bekannt else name
        if name in bekannt and name not in zeilen.setdefault(t.start[0], []):
            zeilen[t.start[0]].append(name)
    return zeilen


def python_erklaeren(code):
    try:
        baum = ast.parse(code)  # nur lesen, nie ausführen
        speichern = {k.lineno for k in ast.walk(baum) if isinstance(k, (ast.Assign, ast.AugAssign, ast.AnnAssign))}
        zeilen = woerter_pro_zeile(code)
    except SyntaxError as f:
        st.error(f"🙀 Ey! In Zeile {f.lineno} stimmt etwas nicht: {f.msg}")
        st.write("Prüfe: Klammern zu? Anführungszeichen zu? `:` am Ende? Richtig eingerückt?")
        return
    except (ValueError, RecursionError, MemoryError, tokenize.TokenError):
        st.error("Diesen Code kann ich nicht lesen.")
        return
    st.success("Der Code ist richtig geschrieben. ✅")
    for nr, zeile in enumerate(code.split("\n"), 1):
        if not zeile.strip():
            continue
        with st.container(border=True):
            st.code(zeile.strip())
            if zeile.strip().startswith("#"):
                st.write("📝 Ein Kommentar: eine Notiz für Menschen, Python überspringt sie.")
                continue
            namen = zeilen.get(nr, [])
            if nr in speichern:
                st.write("🗄️ **=** speichert den rechten Wert unter dem linken Namen (wie eine beschriftete Schublade).")
            for name in namen:
                bild, achten = wissen()[name]
                st.markdown(f"**`{name}`** {bild}")
                if name in WO:
                    st.write(f"🌍 Benutzt man für: {WO[name][0]}. Steht meist: {WO[name][1]}.")
                st.write(f"⚠️ Achte darauf: {achten}")
            if not namen and nr not in speichern:
                st.write("🤔 Diese Zeile nutzt eigene Namen. Ich kenne dafür keine Erklärung.")


def terminal_erklaeren(code):
    for zeile in code.split("\n"):
        teile = zeile.split()
        if not teile:
            continue
        with st.container(border=True):
            st.code(zeile.strip())
            gefunden = False
            for wort in teile:
                if wort in TERMINAL:
                    was, wo, achten = TERMINAL[wort]
                    st.markdown(f"**`{wort}`** {was}.")
                    st.write(f"🌍 Wo: {wo}")
                    st.write(f"⚠️ Achte darauf: {achten}")
                    gefunden = True
            if not gefunden:
                st.write("🤔 Diesen Befehl kenne ich noch nicht. Führe ihn nicht aus, bevor du weißt, was er macht.")


def uebersetzer_seite():
    st.header("🔤 Code-Übersetzer")
    st.write("Schreib oder kopier Code hinein, ich erkläre ihn Zeile für Zeile.")
    art = st.radio("Was ist es?", ["🐍 Python", "⌨️ Terminal-Befehle"], horizontal=True)
    python = art.startswith("🐍")
    code = st.text_area("Dein Code", BEISPIEL if python else "cd projekte\nls -la", height=170,
                        max_chars=3000, key=f"ueb_{python}")
    if st.button("🔍 Erklären"):
        (python_erklaeren if python else terminal_erklaeren)(code)
    st.caption("Hinweis: Keine Passwörter oder Schlüssel hineinschreiben. Der Übersetzer kennt die Grundbefehle, nicht alles.")
