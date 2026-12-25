# Kleine Spiele für zwei Personen am selben Gerät
import random
import secrets

import streamlit as st

from fragen import alle_fragen

REIHEN = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def stand(name, **werte):
    d = st.session_state.get(name)
    if d is None:
        d = st.session_state[name] = {}
    d.update(werte)


def mein_zug(nr):
    """Am selben Gerät darf immer geklickt werden, online nur, wer dran ist."""
    ich = st.session_state.get("online_ich")
    if ich is None or ich == nr % 2:
        return True
    st.toast("Du bist noch nicht dran 😺")
    return False


def neue_frage():
    f = random.choice(alle_fragen())
    return f["frage"], random.sample(f["antworten"], len(f["antworten"])), f["richtig"]


def gewinner(brett):
    for a, b, c in REIHEN:
        if brett[a] and brett[a] == brett[b] == brett[c]:
            return brett[a]
    return None


# ---------- XOX ----------
def xox_neu():
    stand("xox", brett=[""] * 9, dran="X", feld=None, frage=None, info="", it=st.session_state.get("xox", {}).get("it", False))


def setzen(spiel, feld):
    spiel["brett"][feld] = spiel["dran"]
    spiel["dran"] = "O" if spiel["dran"] == "X" else "X"


def feld_klick(feld):
    spiel = st.session_state.xox
    if not mein_zug(0 if spiel["dran"] == "X" else 1):
        return
    if spiel["it"]:
        spiel.update(feld=feld, frage=neue_frage(), info="")
    else:
        setzen(spiel, feld)


def xox_antwort(antwort):
    spiel = st.session_state.xox
    if not spiel["frage"] or not mein_zug(0 if spiel["dran"] == "X" else 1):
        return
    if antwort == spiel["frage"][2]:
        setzen(spiel, spiel["feld"])
        spiel["info"] = "Richtig! 😺"
    else:
        spiel["info"] = f"Falsch! Richtig war: {spiel['frage'][2]}"
        spiel["dran"] = "O" if spiel["dran"] == "X" else "X"
    spiel.update(feld=None, frage=None)


def xox():
    if not st.session_state.get("xox"):
        xox_neu()
    spiel = st.session_state.xox
    if st.session_state.get("online_ich") in (None, 0):
        spiel["it"] = st.toggle("🧠 IT-Modus: Erst eine Frage richtig beantworten, dann setzen", key="it_modus", on_change=xox_neu)
    sieger = gewinner(spiel["brett"])
    voll = all(spiel["brett"])

    if sieger:
        st.success(f"🏆 {sieger} hat gewonnen!")
    elif voll:
        st.info("Unentschieden! 🤝")
    else:
        st.write(f"**{spiel['dran']}** ist dran.")
    if spiel["info"]:
        st.write(spiel["info"])

    with st.container(key="brett"):
        for zeile in range(3):
            spalten = st.columns(3)
            for s in range(3):
                i = zeile * 3 + s
                zeichen = {"X": "❌", "O": "⭕"}.get(spiel["brett"][i], "⬜")
                spalten[s].button(zeichen, key=f"feld{i}", on_click=feld_klick, args=(i,), width="stretch",
                                  disabled=bool(spiel["brett"][i] or sieger or spiel["frage"]))

    if spiel["frage"]:
        text, antworten, _ = spiel["frage"]
        st.markdown(f"**Frage für {spiel['dran']}:** {text}")
        for n, a in enumerate(antworten):
            st.button(a, key=f"xa{n}", on_click=xox_antwort, args=(a,))
    st.button("🔄 Neue Runde", on_click=xox_neu)


# ---------- IT-Duell ----------
def duell_neu():
    stand("duell", punkte=[0, 0], nr=0, frage=neue_frage(), info="")


def duell_antwort(antwort):
    d = st.session_state.duell
    if not mein_zug(d["nr"]):
        return
    if antwort == d["frage"][2]:
        d["punkte"][d["nr"] % 2] += 1
        d["info"] = "Richtig! 😺"
    else:
        d["info"] = f"Falsch! Richtig war: {d['frage'][2]}"
    d["nr"] += 1
    d["frage"] = neue_frage()


def duell():
    a, b = st.columns(2)
    namen = [a.text_input("Spieler 1", "Katze", max_chars=15), b.text_input("Spieler 2", "Tiger", max_chars=15)]
    if not st.session_state.get("duell"):
        duell_neu()
    d = st.session_state.duell
    a.metric("Punkte Spieler 1", d["punkte"][0])
    b.metric("Punkte Spieler 2", d["punkte"][1])
    if d["info"]:
        st.write(d["info"])
    if d["nr"] < 10:
        text, antworten, _ = d["frage"]
        st.markdown(f"**Frage {d['nr'] + 1} von 10 für {namen[d['nr'] % 2]}:** {text}")
        for n, antwort in enumerate(antworten):
            st.button(antwort, key=f"du{d['nr']}-{n}", on_click=duell_antwort, args=(antwort,))
    else:
        p1, p2 = d["punkte"]
        st.success("Unentschieden! 🤝" if p1 == p2 else f"🏆 {namen[0 if p1 > p2 else 1]} gewinnt!")
    st.button("🔄 Neues Duell", on_click=duell_neu)


# ---------- Zahlenraten ----------
def raten_neu():
    stand("raten", zahl=random.randint(1, 100), versuche=0, info="")


def raten():
    st.write("Abwechselnd raten: Wer die Zahl von 1 bis 100 trifft, gewinnt.")
    if not st.session_state.get("raten"):
        raten_neu()
    r = st.session_state.raten
    with st.form("rate_form"):
        tipp = st.number_input("Dein Tipp", 1, 100, 50)
        if st.form_submit_button("Raten") and mein_zug(r["versuche"]):
            wer = r["versuche"] % 2 + 1
            r["versuche"] += 1
            if tipp == r["zahl"]:
                r["info"] = f"🏆 Spieler {wer} hat es! Die Zahl war {tipp}."
            else:
                r["info"] = f"Spieler {wer}: {tipp} ist zu {'klein' if tipp < r['zahl'] else 'groß'}."
    st.write(r["info"])
    st.button("🔄 Neue Zahl", on_click=raten_neu)
    with st.expander("🐍 So geht das Spiel in Python (zum Nachtippen)"):
        st.code('''import random

zahl = random.randint(1, 100)
tipp = 0
while tipp != zahl:
    tipp = int(input("Dein Tipp: "))
    if tipp < zahl:
        print("Zu klein")
    elif tipp > zahl:
        print("Zu groß")
print("Gewonnen!")''')


# ---------- Schneller oder langsamer? ----------
# (Frage, richtige Antwort, falsche Antwort, Erklärung)
TECHNIK = [
    ("Was ist schneller: SSD oder HDD?", "SSD", "HDD", "Die SSD hat keine beweglichen Teile, die HDD muss erst eine Scheibe drehen."),
    ("Was ist schneller: RAM oder SSD?", "RAM", "SSD", "RAM ist der Schreibtisch, die SSD der Schrank."),
    ("Was vergisst alles, wenn der Strom aus ist?", "RAM", "SSD", "RAM ist nur das Kurzzeitgedächtnis."),
    ("Was ist schneller: CPU-Cache oder RAM?", "CPU-Cache", "RAM", "Der Cache sitzt direkt im Prozessor."),
    ("Was ist schneller: NVMe-SSD oder SATA-SSD?", "NVMe-SSD", "SATA-SSD", "NVMe nutzt PCIe, das ist die breitere Straße."),
    ("Was rechnet viele Bildpunkte gleichzeitig?", "GPU (Grafikkarte)", "CPU", "Die GPU hat sehr viele kleine Rechenkerne."),
    ("Was ist das Gehirn des Computers?", "CPU", "Netzteil", "Die CPU führt die Befehle aus."),
    ("Was verbindet alle Teile im PC?", "Mainboard", "Gehäuse", "Auf dem Mainboard steckt alles zusammen."),
    ("Was ist schneller: USB 2.0 oder USB 3.0?", "USB 3.0", "USB 2.0", "USB 3.0 schafft 5 Gbit/s, USB 2.0 nur 480 Mbit/s."),
    ("Was ist größer: 1 GB oder 1 TB?", "1 TB", "1 GB", "1 TB sind etwa 1000 GB."),
    ("Was ist meist stabiler: LAN-Kabel oder WLAN?", "LAN-Kabel", "WLAN", "Beim Kabel stören keine Wände."),
    ("Was ist weiter weg vom Router besser empfangbar: 2,4 GHz oder 5 GHz?", "2,4 GHz", "5 GHz", "2,4 GHz kommt weiter, 5 GHz ist in der Nähe schneller."),
    ("Was ist schneller: Glasfaser oder DSL?", "Glasfaser", "DSL", "Glasfaser schickt Licht statt Strom."),
    ("Welches Gerät verbindet dein Heimnetz mit dem Internet?", "Router", "Switch", "Der Router ist die Tür nach draußen."),
    ("Welches Gerät verteilt Daten im eigenen LAN per MAC-Adresse?", "Switch", "Modem", "Der Switch ist der Postbote im Haus."),
    ("Was übersetzt Namen wie google.de in IP-Adressen?", "DNS", "DHCP", "DNS ist das Telefonbuch des Internets."),
    ("Was verteilt automatisch IP-Adressen?", "DHCP", "DNS", "DHCP gibt jedem Gerät eine Nummer."),
    ("Was ist verschlüsselt: HTTP oder HTTPS?", "HTTPS", "HTTP", "Das S steht für sicher."),
    ("Was prüft, ob Daten angekommen sind: TCP oder UDP?", "TCP", "UDP", "TCP ist wie ein Einschreiben."),
    ("Was nimmt man eher für Live-Spiele: UDP oder TCP?", "UDP", "TCP", "UDP wartet nicht auf Bestätigungen."),
    ("Welcher Ping ist besser: 15 ms oder 150 ms?", "15 ms", "150 ms", "Ping ist die Wartezeit, weniger ist besser."),
    ("Welche Adresse ist fest für die Netzwerkkarte gedacht?", "MAC-Adresse", "IP-Adresse", "Die MAC ist wie eine Seriennummer."),
    ("Welche ist eine private IP-Adresse?", "192.168.0.10", "8.8.8.8", "192.168.x.x gilt nur im Heimnetz."),
    ("Was schützt ein Netz wie ein Türsteher?", "Firewall", "Repeater", "Die Firewall entscheidet, wer rein darf."),
]


def technik_neu():
    fragen = []
    for frage, richtig, falsch, erklaert in random.sample(TECHNIK, 10):
        fragen.append((frage, random.sample([richtig, falsch], 2), richtig, erklaert))
    stand("technik", fragen=fragen, nr=0, punkte=[0, 0], info="")


def technik_antwort(antwort):
    t = st.session_state.technik
    if not mein_zug(t["nr"]):
        return
    _, _, richtig, erklaert = t["fragen"][t["nr"]]
    if antwort == richtig:
        t["punkte"][t["nr"] % 2] += 1
        t["info"] = f"Richtig! 😺 {erklaert}"
    else:
        t["info"] = f"Falsch! Richtig ist {richtig}. {erklaert}"
    t["nr"] += 1


def technik():
    st.write("SSD oder HDD? Router oder Switch? Abwechselnd antworten, 10 Fragen.")
    if not st.session_state.get("technik"):
        technik_neu()
    t = st.session_state.technik
    a, b = st.columns(2)
    a.metric("Spieler 1", t["punkte"][0])
    b.metric("Spieler 2", t["punkte"][1])
    if t["info"]:
        st.info(t["info"])
    if t["nr"] < 10:
        frage, antworten, _, _ = t["fragen"][t["nr"]]
        st.markdown(f"**Frage {t['nr'] + 1} für Spieler {t['nr'] % 2 + 1}:** {frage}")
        links, rechts = st.columns(2)
        for spalte, antwort, n in zip((links, rechts), antworten, (0, 1)):
            spalte.button(antwort, key=f"te{t['nr']}-{n}", on_click=technik_antwort, args=(antwort,), width="stretch")
    else:
        p1, p2 = t["punkte"]
        st.success("Unentschieden! 🤝" if p1 == p2 else f"🏆 Spieler {1 if p1 > p2 else 2} gewinnt!")
    st.button("🔄 Neues Technik-Spiel", on_click=technik_neu)


# ---------- PC-Liebe (für Paare) ----------
LIEBT, MAG, HASST = "💖 Große Liebe (braucht er)", "💛 Mag er (nett, aber kein Muss)", "💔 Hasst er"
PC_LIEBE = [
    ("🧠 CPU (Prozessor)", LIEBT, "Sie ist sein Gehirn. Ohne sie denkt er nichts."),
    ("🦴 Mainboard", LIEBT, "Sein Skelett und seine Nerven: Alles hängt daran."),
    ("❤️ Netzteil", LIEBT, "Sein Herz: Es pumpt Strom überallhin."),
    ("💭 RAM", LIEBT, "Sein Kurzzeitgedächtnis. Ohne RAM startet er nicht."),
    ("📚 SSD oder HDD", LIEBT, "Sein Langzeitgedächtnis: Hier wohnen Windows und deine Fotos."),
    ("❄️ CPU-Kühler", LIEBT, "Wie Schwitzen beim Menschen: Sonst überhitzt er."),
    ("🐧 Betriebssystem", LIEBT, "Seine Seele: Windows, Linux oder macOS sagt allen, was zu tun ist."),
    ("💪 Extra-Grafikkarte", MAG, "Wie Muskeln fürs Gaming. Oft reicht die Grafik im Prozessor."),
    ("👕 Schönes Gehäuse", MAG, "Seine Kleidung: schützt und sieht gut aus."),
    ("🌈 RGB-Lichter", MAG, "Sein Schmuck. Macht ihn nicht schneller."),
    ("📷 Webcam", MAG, "Zusätzliche Augen, er lebt auch ohne."),
    ("🔊 Lautsprecher", MAG, "Seine Stimme, aber denken kann er auch stumm."),
    ("🖨️ Drucker", MAG, "Ein Freund, der manchmal nervt."),
    ("💿 CD-Laufwerk", MAG, "Eine alte Liebe, viele PCs haben keins mehr."),
    ("🦠 Virus", HASST, "Macht ihn krank und verbreitet sich weiter."),
    ("🐴 Trojaner", HASST, "Tut lieb wie ein Geschenk und bringt Ärger mit."),
    ("🔒 Ransomware", HASST, "Sperrt deine Dateien und will Geld."),
    ("🕵️ Spyware", HASST, "Ein Spion, der heimlich zuschaut."),
    ("🎣 Phishing-Mail", HASST, "Ein Köder, um dein Passwort zu angeln."),
    ("🌪️ Staub", HASST, "Verstopft die Lüfter wie eine verstopfte Nase."),
    ("💧 Wasser", HASST, "Kurzschluss: Wasser und Strom sind keine Freunde."),
    ("🔥 Hitze", HASST, "Macht ihn langsam und kann ihn beschädigen."),
    ("⚡ Überspannung", HASST, "Ein Stromschlag für seine Teile."),
]


def liebe_neu():
    stand("liebe", karten=random.sample(PC_LIEBE, 10), nr=0, punkte=0, info="")


def liebe_antwort(antwort):
    l = st.session_state.liebe
    if not mein_zug(l["nr"]):
        return
    _, richtig, erklaert = l["karten"][l["nr"]]
    if antwort == richtig:
        l["punkte"] += 1
        l["info"] = f"Richtig! 💕 {erklaert}"
    else:
        l["info"] = f"Fast! Richtig ist: {richtig}. {erklaert}"
    l["nr"] += 1


def liebe():
    st.write("Ein Spiel für Paare 💑: Liebt der PC das, mag er es nur oder hasst er es? "
             "Ihr antwortet abwechselnd und füllt **zusammen** das Liebes-Meter.")
    a, b = st.columns(2)
    namen = [a.text_input("Spitzname 1", "Kätzchen", max_chars=15), b.text_input("Spitzname 2", "Bärchen", max_chars=15)]
    if not st.session_state.get("liebe"):
        liebe_neu()
    l = st.session_state.liebe
    st.progress(l["punkte"] / 10, text=f"💕 Liebes-Meter: {l['punkte'] * 10} %")
    if l["info"]:
        st.info(l["info"])
    if l["nr"] < 10:
        st.subheader(l["karten"][l["nr"]][0])
        st.write(f"**{namen[l['nr'] % 2]}** ist dran:")
        for n, wahl in enumerate((LIEBT, MAG, HASST)):
            st.button(wahl, key=f"li{l['nr']}-{n}", on_click=liebe_antwort, args=(wahl,), width="stretch")
    else:
        if l["punkte"] >= 8:
            st.success(f"{namen[0]} 💖 {namen[1]}: Traumpaar! Ihr versteht den PC.")
        elif l["punkte"] >= 5:
            st.success("Gutes Team! 💛 Noch eine Runde?")
        else:
            st.success("Der PC ist verwirrt, aber ihr habt euch. 🤗 Nochmal!")
    st.button("🔄 Neue Liebesrunde", on_click=liebe_neu)


# ---------- Liebes-PC bauen ----------
GUTE = {
    "🧠 CPU": "Die CPU zieht ein: 'Ich denke nur an dich.' Sie rechnet alle Befehle.",
    "🦴 Mainboard": "Prinz Mainboard breitet die Arme aus: An ihm findet jeder seinen Platz.",
    "❤️ Netzteil": "Bumm bumm! Das Netzteil bringt Strom. Endlich Herzklopfen.",
    "💭 RAM": "RAM merkt sich jedes Date, aber nur, bis der Strom ausgeht.",
    "📚 SSD": "Die SSD vergisst nie euren Jahrestag: Sie speichert dauerhaft.",
    "❄️ Kühler": "Der Kühler pustet liebevoll: Keiner soll überhitzen.",
    "🐧 Betriebssystem": "Das Betriebssystem stellt alle einander vor. Ohne es redet keiner richtig.",
}
# Name: (Geschichte, richtige Rettung, falsche Rettung, was man lernt)
BOESE = {
    "🦠 Virus": ("💔 Skandal! Die CPU ist fremdgegangen: Heimlich rechnet sie nur noch für einen Virus aus einem Mail-Anhang. Prinz Mainboard wartet und wartet ... alles ist soooo langsam.",
               "🛡️ Virenscanner starten", "🍫 Schokolade schenken", "Ein Virus verbraucht Rechenleistung und verbreitet sich. Öffne keine unbekannten Anhänge."),
    "🐴 Trojaner": ("💔 Ein schöner Fremder bringt ein Geschenk: 'Gratis-Spiel, nur für dich!' Der PC schmilzt dahin. Nachts öffnet der Fremde heimlich die Hintertür für seine Freunde.",
                  "🛡️ Entfernen und nur aus offiziellen Quellen laden", "🎁 Noch ein Geschenk annehmen", "Ein Trojaner tarnt sich als nützliches Programm."),
    "🔒 Ransomware": ("💔 Der eifersüchtige Ex ist da! Er sperrt das Fotoalbum ab und ruft: 'Erst Geld, dann Erinnerungen!' Die SSD weint.",
                    "💾 PC neu aufsetzen und Backup einspielen", "💸 Sofort bezahlen", "Ein Backup rettet dich. Bezahlen garantiert nichts."),
    "🕵️ Spyware": ("💔 Ein heimlicher Verehrer liest das Tagebuch und jede Tastatur-Nachricht mit. Die Tastatur ist schockiert: 'Er weiß alles!'",
                  "🧹 Anti-Spyware und Updates", "📔 Tagebuch weiterschreiben", "Spyware spioniert dich aus. Updates schließen Lücken."),
    "🎣 Phishing-Mail": ("💔 Liebesbrief! 'Mein Schatz, schick mir schnell dein Passwort.' Der PC wird rot ... aber der Absender heißt liebe@b4nk-xyz.com.",
                       "🔍 Absender prüfen und Mail löschen", "💌 Passwort mit Herzchen schicken", "Niemand Seriöses fragt per Mail nach deinem Passwort."),
    "😴 Firewall ausschalten": ("💔 Die Firewall, der treue Bodyguard, macht ein Nickerchen. Sofort stehen fremde Verehrer im Schlafzimmer des Routers Schlange.",
                              "🧱 Firewall wieder einschalten", "🛏️ Ihr eine Decke bringen", "Die Firewall entscheidet, welche Verbindungen rein dürfen."),
    "🌪️ Staub": ("💔 Der Kühler bekommt keine Luft mehr und zieht ins Gästezimmer. Die CPU wird heiß ... vor Wut.",
                "💨 PC ausschalten und entstauben", "🌸 Parfüm reinsprühen", "Staub verstopft die Lüfter, dann überhitzt der PC."),
}


def bauen_neu():
    stand("bauen", drin=[], drama=None, info="", zug=0, rettungen=[])


def einbauen(teil):
    b = st.session_state.bauen
    b["zug"] += 1
    if teil in GUTE:
        b["drin"].append(teil)
        b["info"] = GUTE[teil]
    else:
        b["drama"] = teil
        b["rettungen"] = random.sample(BOESE[teil][1:3], 2)
        b["info"] = ""


def retten(antwort):
    b = st.session_state.bauen
    _, richtig, _, lernen = BOESE[b["drama"]]
    b["zug"] += 1
    if antwort == richtig:
        b["info"] = f"💞 Versöhnung! Alle haben sich wieder lieb. Merke: {lernen}"
        b["drama"] = None
    else:
        b["info"] = "🙈 Das macht es nicht besser ... versuch das andere!"


def bauen():
    st.write("Zieht alles in das PC-Herz, was er zum Leben braucht. Aber Vorsicht, wen ihr reinlasst! 👀")
    if not st.session_state.get("bauen"):
        bauen_neu()
    b = st.session_state.bauen
    herz = "💔" if b["drama"] else "💖"
    inhalt = " ".join(t.split()[0] for t in b["drin"]) or "... noch ganz leer"
    z = b["zug"]
    # Neuer Name pro Zug, damit die Animation jedes Mal neu startet
    st.markdown(f"""<style>@keyframes zieh{z} {{from {{transform: scale(1.6) rotate(-12deg); opacity: 0;}} to {{transform: scale(1); opacity: 1;}}}}</style>
<div style="border:4px solid #f9a8d4; border-radius:28px; background:#fff5f9; text-align:center; padding:18px;">
<div style="font-size:70px; animation: zieh{z} 0.8s ease-out;">{herz}🖥️</div>
<div style="font-size:34px;">{inhalt}</div></div>""", unsafe_allow_html=True)
    st.progress(len(b["drin"]) / len(GUTE), text=f"{len(b['drin'])} von {len(GUTE)} wichtigen Teilen")

    if b["drama"]:
        st.error(BOESE[b["drama"]][0])
        st.write("**Wie rettet ihr die Liebe?**")
        for n, antwort in enumerate(b["rettungen"]):
            st.button(antwort, key=f"re{z}-{n}", on_click=retten, args=(antwort,), width="stretch")
    if b["info"]:
        st.info(b["info"])

    if len(b["drin"]) == len(GUTE) and not b["drama"]:
        st.success("💒 Happy End! Der PC fährt hoch und sagt: 'Ja, ich will ... booten!'")
    elif not b["drama"]:
        teile = list(GUTE)[:] + list(BOESE)
        random.Random(7).shuffle(teile)
        spalten = st.columns(2)
        offen = [t for t in teile if t not in b["drin"]]
        for n, teil in enumerate(offen):
            spalten[n % 2].button(teil, key=f"ba-{teil}", on_click=einbauen, args=(teil,), width="stretch")
    st.button("🔄 Neue Liebesgeschichte", on_click=bauen_neu)


SPIELE = {"💘 Liebes-PC bauen": bauen, "💕 PC-Liebe": liebe, "❌⭕ XOX": xox,
          "⚔️ IT-Duell": duell, "⚡ Hardware & Netzwerke": technik, "🔢 Zahlenraten": raten}
STAENDE = ["xox", "duell", "raten", "technik", "liebe", "bauen"]


# ---------- Online ----------
@st.cache_resource
def raeume():
    return {}  # gemeinsam für alle Besucher, weg nach einem Neustart der Seite


def verlassen():
    for name in STAENDE + ["raum", "online_ich", "spiel_wahl"]:
        st.session_state.pop(name, None)


def raum_erstellen():
    alle = raeume()
    while len(alle) >= 200:  # ältesten Raum löschen
        alle.pop(next(iter(alle)))
    code = "".join(secrets.choice("ABCDEFGHJKLMNPQRSTUVWXYZ23456789") for _ in range(5))
    verlassen()
    alle[code] = {"spiel": next(iter(SPIELE)), "gast": False, "staende": {n: {} for n in STAENDE}}
    st.session_state.update(raum=code, online_ich=0)


def raum_beitreten():
    code = st.session_state.code_eingabe.strip().upper()
    raum = raeume().get(code)
    if not raum or raum["gast"]:
        st.toast("Diesen Raum gibt es nicht oder er ist voll.")
        return
    verlassen()
    raum["gast"] = True
    st.session_state.update(raum=code, online_ich=1)


@st.fragment(run_every=2)  # alle 2 Sekunden nachschauen, was der andere gemacht hat
def online_spiel():
    raum = raeume().get(st.session_state.get("raum"))
    if raum is None:
        st.warning("Der Raum ist nicht mehr da. Erstellt einen neuen.")
        return
    for name in STAENDE:
        st.session_state[name] = raum["staende"][name]
    ich = st.session_state.online_ich
    if not raum["gast"]:
        st.info(f"Schick deinem Schatz diesen Code: **{st.session_state.raum}** 💌 Warte auf Spieler 2 ...")
    else:
        st.success(f"Ihr seid verbunden! Du bist **Spieler {ich + 1}**" + (" (❌)" if ich == 0 else " (⭕)") + ".")
    if ich == 0:
        raum["spiel"] = st.selectbox("Welches Spiel?", list(SPIELE), key="spiel_wahl")
    else:
        st.write(f"Spiel: **{raum['spiel']}** (Spieler 1 wählt aus)")
    SPIELE[raum["spiel"]]()


def spiele_seite():
    st.header("🕹️ Spiele zu zweit")
    st.markdown("<style>.st-key-brett [data-testid='stHorizontalBlock'] {flex-wrap: nowrap;} "
                ".st-key-brett [data-testid='stColumn'] {min-width: 0;}</style>", unsafe_allow_html=True)
    wo = st.radio("Wo spielt ihr?", ["📱 Ein Gerät", "🌐 Online (zwei Geräte)"], horizontal=True)
    if wo == "📱 Ein Gerät":
        if "raum" in st.session_state:
            verlassen()
        SPIELE[st.radio("Welches Spiel?", list(SPIELE), horizontal=True)]()
    elif "raum" not in st.session_state:
        st.button("💞 Neuen Raum erstellen", on_click=raum_erstellen)
        st.text_input("Oder Code eingeben", key="code_eingabe", max_chars=5)
        st.button("➡️ Beitreten", on_click=raum_beitreten)
    else:
        st.button("🚪 Raum verlassen", on_click=verlassen)
        online_spiel()
