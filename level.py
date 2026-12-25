# Lernen Level nach Level. Die erste Antwort in jeder Frage ist die richtige (wird gemischt).
import random
from urllib.parse import quote_plus

import streamlit as st


def L(titel, v1, v2, code, achten, fragen, aufgabe, loesung):
    return dict(titel=titel, v1=v1, v2=v2, code=code, achten=achten,
                fragen=fragen, aufgabe=aufgabe, loesung=loesung)


LEVEL = [
    L("print", "📢 Wie ein Lautsprecher am Bahnhof.", "🖨️ Wie ein Kassenzettel.", 'print("Hallo")', "Text braucht Anführungszeichen.",
      [("Was macht print?", "Etwas anzeigen", "Etwas speichern", "Etwas löschen"),
       ("Was ist richtig?", 'print("Hi")', "print Hi", 'Print("Hi")'),
       ("Was kommt bei print(2 + 3)?", "5", "2 + 3", "23")],
      "Lass den Computer das Wort Katze anzeigen.", 'print("Katze")'),
    L("Variablen", "🗄️ Wie eine Schublade mit Etikett.", "📦 Wie ein beschrifteter Karton.", 'name = "Mia"\nprint(name)', "= bedeutet: speichern.",
      [("Was macht x = 5?", "Speichert 5 in x", "Fragt, ob x 5 ist", "Zeigt 5"),
       ("Welcher Name ist erlaubt?", "mein_alter", "mein alter", "2alter"),
       ("x = 2, dann x = 7. Was ist x?", "7", "2", "9")],
      "Speichere die Zahl 10 in der Variable punkte.", "punkte = 10"),
    L("input", "🥙 'Mit alles?' und dann warten.", "🏧 Der Geldautomat wartet.", 'name = input("Name? ")', "Die Antwort ist immer Text.",
      [("Was macht input?", "Wartet auf eine Eingabe", "Zeigt nur an", "Beendet das Programm"),
       ("Welche Art hat die Antwort?", "Text (str)", "Zahl (int)", "True/False"),
       ("Wie wird daraus eine Zahl?", "int(...)", "str(...)", "len(...)")],
      'Frag nach der Stadt mit dem Text "Stadt?" und speichere sie in stadt.', 'stadt = input("Stadt?")'),
    L("Rechnen", "🧮 Wie ein Taschenrechner.", "🧾 Wie die Kasse im Supermarkt.", "print(7 // 2)\nprint(7 % 2)", "// teilt ganz, % gibt den Rest.",
      [("Was ist 7 % 2?", "1", "3", "3.5"),
       ("Was ist 2 ** 3?", "8", "6", "23"),
       ("Was ist 10 / 2?", "5.0", "5", "2")],
      "Zeig das Ergebnis von 6 mal 7 an (der Computer soll rechnen).", "print(6 * 7)"),
    L("if und else", "☔ Regen? Dann Schirm.", "🚦 Grün? Dann fahren.", 'if alter >= 18:\n    print("Ja")\nelse:\n    print("Nein")', "Doppelpunkt und Einrücken.",
      [("Was fragt == ?", "Ist es gleich?", "Speichern", "Ungleich?"),
       ("Was steht am Ende der if-Zeile?", ":", ";", "."),
       ("Wann läuft else?", "Wenn if nicht stimmt", "Immer", "Nie")],
      "Schreib nur die erste Zeile: wenn x größer als 5 ist.", "if x > 5:"),
    L("Listen", "🛒 Wie ein Einkaufszettel.", "🚃 Wie ein Zug mit Waggons.", 'tiere = ["Katze", "Hund"]\nprint(tiere[0])', "Zählen beginnt bei 0.",
      [("l = [4, 5, 6]. Was ist l[0]?", "4", "5", "6"),
       ("Wie hängt man etwas an?", "l.append(1)", "l.add(1)", "l.plus(1)"),
       ("Was macht len(l)?", "Zählt die Elemente", "Sortiert", "Löscht")],
      "Hänge die Zahl 3 an die Liste zahlen an.", "zahlen.append(3)"),
    L("for-Schleife", "📬 Der Postbote geht Haus für Haus.", "🍽️ Teller einzeln spülen.", "for i in range(3):\n    print(i)", "range(3) ist 0, 1, 2.",
      [("Wie oft läuft range(3)?", "3 Mal", "2 Mal", "4 Mal"),
       ("Erste Zahl von range(3)?", "0", "1", "3"),
       ("Was muss die Zeile darunter sein?", "Eingerückt", "Groß geschrieben", "In Klammern")],
      "Schreib die erste Zeile: eine Schleife mit i, 5 Mal.", "for i in range(5):"),
    L("while-Schleife", "🍜 Iss, solange Suppe da ist.", "⏰ Wecker klingelt, bis du ihn ausmachst.", "x = 3\nwhile x > 0:\n    x = x - 1", "Die Bedingung muss irgendwann falsch werden.",
      [("Wann stoppt while?", "Wenn die Bedingung False ist", "Nach 10 Runden", "Nie"),
       ("Was macht break?", "Bricht die Schleife ab", "Macht Pause", "Startet neu"),
       ("Wie stoppt man eine Endlosschleife?", "control + C", "Cmd + R", "Enter")],
      "Schreib die erste Zeile: solange x kleiner als 10 ist.", "while x < 10:"),
    L("Funktionen", "📖 Ein Rezept, das man oft kocht.", "🔘 Ein eigener Knopf.", 'def hallo(name):\n    return "Hi " + name', "Erst definieren, dann aufrufen.",
      [("Womit beginnt eine Funktion?", "def", "fun", "new"),
       ("Was macht return?", "Gibt ein Ergebnis zurück", "Zeigt an", "Wiederholt"),
       ("Wie ruft man hallo auf?", "hallo()", "def hallo", "call hallo")],
      "Schreib die erste Zeile: Funktion plus mit a und b.", "def plus(a, b):"),
    L("Dictionary", "📖 Wörterbuch: Wort und Bedeutung.", "📇 Kontakte: Name und Nummer.", 'd = {"name": "Mia"}\nprint(d["name"])', "Geschweifte Klammern { }.",
      [("Welche Klammern?", "{ }", "[ ]", "( )"),
       ("d = {'a': 1}. Was ist d['a']?", "1", "a", "Fehler"),
       ("Fragen ohne Absturz?", "d.get('x')", "d['x']", "d.find('x')")],
      'Speichere in d ein Dictionary: Schlüssel "alter", Wert 20.', 'd = {"alter": 20}'),
    L("Fehler abfangen", "🤸 Turnen mit Netz.", "🩹 Pflaster bereithalten.", 'try:\n    int("abc")\nexcept ValueError:\n    print("Keine Zahl")', "try braucht except.",
      [("Was fängt den Fehler?", "except", "catch", "else"),
       ("1 / 0 gibt ...", "ZeroDivisionError", "ValueError", "0"),
       ("int('abc') gibt ...", "ValueError", "KeyError", "abc")],
      "Schreib die Zeile, die einen ValueError abfängt.", "except ValueError:"),
    L("Module", "🧰 Einen Werkzeugkasten holen.", "📚 Ein Buch aus dem Regal nehmen.", "import random\nprint(random.randint(1, 6))", "import steht ganz oben.",
      [("Wie holt man ein Modul?", "import", "get", "load"),
       ("Welches Modul würfelt?", "random", "math", "os"),
       ("Wurzel ziehen?", "math.sqrt(9)", "random.sqrt(9)", "sqrt.math(9)")],
      "Hol das Modul math.", "import math"),
]


def gleich(text):
    return text.replace(" ", "").replace("'", '"')


# Das sagt die Katze bei Fehlern: je Level 3 Fragen und zuletzt die Tipp-Aufgabe
HILFE = [
    ["print ist wie ein Lautsprecher: Es zeigt nur an, es speichert und löscht nichts.",
     "Nach print kommen Klammern, der Text steht in Anführungszeichen. print ist klein geschrieben.",
     "Ohne Anführungszeichen rechnet Python: 2 + 3 ergibt 5.",
     "Schreib print, dann Klammer auf, das Wort in Anführungszeichen, Klammer zu."],
    ["Ein = heißt speichern: Die 5 kommt in die Schublade x.",
     "Namen dürfen keine Leerzeichen haben und nicht mit einer Zahl anfangen.",
     "Die Schublade hat nur Platz für einen Wert. Der neue ersetzt den alten.",
     "Erst der Name, dann =, dann die Zahl ohne Anführungszeichen."],
    ["input stellt eine Frage und wartet, bis du tippst und Enter drückst.",
     "Alles aus input ist Text, auch wenn du eine Zahl eintippst.",
     "int() macht aus dem Text eine ganze Zahl.",
     "Name, =, input, und in die Klammer der Fragetext in Anführungszeichen."],
    ["7 geteilt durch 2 ist 3, Rest 1. Das % gibt dir den Rest.",
     "** heißt hoch: 2 * 2 * 2 = 8.",
     "Das einfache / gibt immer eine Kommazahl: 5.0.",
     "In print steht die Rechnung ohne Anführungszeichen. Mal ist das Zeichen *."],
    ["== vergleicht zwei Dinge. Ein einzelnes = speichert.",
     "Nach der if-Zeile kommt immer ein Doppelpunkt.",
     "else ist Plan B: Es läuft nur, wenn if nicht stimmt.",
     "if, dann x, dann das Größer-Zeichen >, die 5 und am Ende :"],
    ["Python zählt ab 0, also ist l[0] das erste Element.",
     "append hängt hinten etwas an.",
     "len zählt, wie viele Dinge drin sind.",
     "Listenname, Punkt, append, und in die Klammer die 3."],
    ["range(3) gibt 0, 1, 2: das sind drei Runden.",
     "Python fängt beim Zählen mit 0 an.",
     "Alles, was wiederholt wird, muss eingerückt sein (4 Leerzeichen).",
     "for i in range(...): mit der 5 in der Klammer. Doppelpunkt nicht vergessen."],
    ["while läuft, solange die Bedingung True ist.",
     "break ist die Notbremse: raus aus der Schleife.",
     "control + C im Terminal stoppt das Programm.",
     "while, dann x, dann das Kleiner-Zeichen <, die 10 und am Ende :"],
    ["Jede Funktion beginnt mit def (von 'definieren').",
     "return gibt das Ergebnis zurück, print zeigt es nur an.",
     "Zum Aufrufen: Name und Klammern.",
     "def, der Name, in Klammern a und b mit Komma, am Ende :"],
    ["Dictionary: { }. Liste: [ ].",
     "Mit dem Schlüssel 'a' bekommst du den Wert dahinter.",
     "get gibt None statt eines Fehlers, wenn der Schlüssel fehlt.",
     "d = { Schlüssel in Anführungszeichen, Doppelpunkt, Wert }"],
    ["In Python heißt das Netz except.",
     "Durch 0 teilen geht nicht, der Fehler heißt ZeroDivisionError.",
     "Der Wert passt nicht: ValueError.",
     "except, dann der Fehlername, dann :"],
    ["import holt den Werkzeugkasten.",
     "random ist für Zufall, also auch für Würfel.",
     "Erst der Modulname, Punkt, dann die Funktion: math.sqrt(9).",
     "Nur zwei Wörter: import und der Modulname."],
]

YT = "https://www.youtube.com/"
GRUNDLAGEN = YT + "watch?v=FFrrShS7LZw"
KURS = YT + "playlist?list=PL_iftGik6nO5ImMDr_dojcsjahJM3Y7CO"
VIDEOS = [GRUNDLAGEN, GRUNDLAGEN, GRUNDLAGEN, YT + "watch?v=loXS62zXmrk", KURS, GRUNDLAGEN,
          YT + "watch?v=iTQIuZBybfk", YT + "watch?v=ZuLI7N8c4N8", KURS,
          YT + "watch?v=eesV_i3ZlIc", KURS, KURS]

KATZEN_STIL = """
<style>
[data-testid="stColumn"]:has(.st-key-katze) {position: sticky; top: 70px; align-self: flex-start;}
.st-key-katze {background: #fdf2f8; border: 3px solid #f9a8d4; border-radius: 24px; padding: 16px; max-height: 80vh; overflow-y: auto; flex-wrap: nowrap;}
.gesicht {font-size: 64px; text-align: center; animation: wackeln 2s ease-in-out infinite;}
@keyframes wackeln {50% {transform: rotate(8deg);}}
</style>
"""


def katze(nr, fehler):
    """Rechte Seite: Die Katze erklärt jeden Fehler."""
    with st.container(key="katze"):
        gesicht = "😺" if fehler is None else "🙀" if fehler else "😻"
        st.markdown(f'<div class="gesicht">{gesicht}</div>', unsafe_allow_html=True)
        if fehler is None:
            st.write("**Miau! Ich bin deine Lernkatze.** Drück auf Prüfen. Wenn etwas falsch ist, erkläre ich es dir hier.")
        elif not fehler:
            st.write("**Super gemacht!** Alles richtig. 🐾")
        else:
            st.write("**Ey! Kein Stress, so geht das:** 🐾")
            for titel, richtig, erklaert in fehler:
                st.markdown(f"**❌ {titel}**")
                st.write(erklaert)
                st.caption("Richtig ist:")
                st.code(richtig)
        st.link_button("▶️ Video dazu ansehen", VIDEOS[nr - 1])
        suche = "python " + LEVEL[nr - 1]["titel"] + " erklärt deutsch"
        st.link_button("🔍 Mehr Videos suchen", YT + "results?search_query=" + quote_plus(suche))


def level_seite():
    st.set_page_config(layout="wide")
    st.markdown(KATZEN_STIL, unsafe_allow_html=True)
    st.header("🏆 Level für Level")
    offen = st.session_state.setdefault("offen", 1)
    geschafft = offen - 1
    st.progress(min(geschafft, len(LEVEL)) / len(LEVEL), text=f"{geschafft} von {len(LEVEL)} geschafft")
    if geschafft == len(LEVEL):
        st.success("Alle Level geschafft! 🎉😺")

    namen = [f"Level {i}: {LEVEL[i - 1]['titel']}" for i in range(1, min(offen, len(LEVEL)) + 1)]
    wahl = st.selectbox("Dein Level", namen, index=len(namen) - 1, key=f"wahl{offen}")
    nr = namen.index(wahl) + 1
    lv = LEVEL[nr - 1]

    links, rechts = st.columns([2, 1], gap="large")
    with links:
        st.write(lv["v1"])
        st.write(lv["v2"])
        st.code(lv["code"])
        st.info("Darauf achten: " + lv["achten"])

        with st.form(f"level{nr}"):
            antworten = []
            for i, (frage, *auswahl) in enumerate(lv["fragen"]):
                gemischt = random.Random(f"{nr}-{i}").sample(auswahl, len(auswahl))
                antworten.append(st.radio(frage, gemischt, index=None, key=f"l{nr}f{i}"))
            getippt = st.text_input("⌨️ Selber tippen: " + lv["aufgabe"], key=f"l{nr}tipp")
            fertig = st.form_submit_button("Prüfen")

        meldung = st.empty()

    fehler = None
    if fertig:
        fehler = []
        for i, (f, a) in enumerate(zip(lv["fragen"], antworten)):
            if a != f[1]:
                fehler.append((f[0], f[1], HILFE[nr - 1][i]))
        if gleich(getippt) != gleich(lv["loesung"]):
            fehler.append(("Tipp-Aufgabe: " + lv["aufgabe"], lv["loesung"], HILFE[nr - 1][3]))
        if fehler:
            meldung.error("Noch nicht ganz. Schau nach rechts zur Katze! 🐱")
        elif nr == offen:
            st.session_state.offen = offen + 1
            st.balloons()
            st.rerun()
        else:
            meldung.success("Richtig! 😺")

    with rechts:
        katze(nr, fehler)
