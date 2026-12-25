# Lektionen für Netzwerke, Linux, Windows, Cybersecurity und die Lern-Ecke rechts
import random

import streamlit as st

from fragen import alle_fragen

# (Titel, Vergleich 1, Vergleich 2, Befehl/Beispiel, Darauf achten)
THEMEN_SEITEN = {
    "🌐 Netzwerke": [
        ("IP-Adresse: die Adresse eines Geräts", "🏠 Wie eine Hausanschrift.", "📞 Wie eine Telefonnummer.", "ipconfig        (Windows)\nip a            (Linux)", "192.168.x.x ist eine private Adresse im Heimnetz."),
        ("MAC-Adresse: die Seriennummer der Netzwerkkarte", "🪪 Wie ein Personalausweis.", "🚗 Wie eine Fahrgestellnummer.", "ipconfig /all   (Windows)\nip link         (Linux)", "Sie gilt nur im eigenen Netz."),
        ("Router: die Tür ins Internet", "🚪 Wie die Haustür nach draußen.", "📮 Wie das Postamt deiner Stadt.", "ipconfig        → 'Standardgateway'", "Ändere das Standard-Passwort des Routers."),
        ("Switch: verteilt im eigenen Netz", "📬 Wie ein Briefträger im Hochhaus.", "🔌 Wie eine schlaue Mehrfachsteckdose.", "PC ── Switch ── Drucker", "Ein Switch ersetzt keinen Router."),
        ("DNS: Namen werden Nummern", "📇 Wie das Kontaktbuch im Handy.", "🗺️ Wie ein Navi, das Namen in Koordinaten übersetzt.", "nslookup example.com", "Geht DNS nicht, wirkt das Internet kaputt."),
        ("DHCP: verteilt Adressen", "🎟️ Wie die Nummer beim Amt.", "🏨 Wie die Rezeption, die Zimmer vergibt.", "ipconfig /renew   (Windows)", "Zwei DHCP-Server im Netz machen Chaos."),
        ("ping: ist jemand da?", "📣 Wie 'Hallo?' rufen und auf das Echo warten.", "🚪 Wie Anklopfen.", "ping example.com", "Manche Server antworten absichtlich nicht."),
        ("Ports: Türen an einem Server", "🏢 Wie Zimmernummern in einem Haus.", "📺 Wie Fernsehkanäle.", "80 = HTTP\n443 = HTTPS\n22 = SSH", "Offene, unnötige Ports sind ein Risiko."),
    ],
    "🐧 Linux": [
        ("pwd: Wo bin ich?", "🗺️ Wie 'Sie sind hier' auf dem Plan.", "📍 Wie dein Standort am Handy.", "pwd", "Alles klein schreiben."),
        ("ls: Was liegt hier?", "👀 Wie in die Schublade schauen.", "📋 Wie ein Inhaltsverzeichnis.", "ls -la", "-a zeigt auch versteckte Dateien."),
        ("cd: Ordner wechseln", "🚶 Wie in ein anderes Zimmer gehen.", "📂 Wie eine Mappe aufschlagen.", "cd Dokumente\ncd ..", "Groß und klein ist ein Unterschied."),
        ("mkdir: neuer Ordner", "📦 Wie einen neuen Karton aufstellen.", "🗂️ Wie eine neue Mappe anlegen.", "mkdir fotos", "Leerzeichen im Namen vermeiden."),
        ("cp und mv: kopieren und verschieben", "🖨️ cp ist der Kopierer.", "🚚 mv ist der Umzugswagen.", "cp a.txt b.txt\nmv b.txt fotos/", "Beide können vorhandene Dateien überschreiben."),
        ("rm: löschen", "🔥 Wie ein Reißwolf, nicht wie der Papierkorb.", "🧨 Weg ist weg.", "rm datei.txt", "Es gibt kein Zurück. Erst zweimal lesen!"),
        ("cat: Datei anzeigen", "📖 Wie ein Buch aufschlagen.", "📜 Wie einen Zettel vorlesen.", "cat notiz.txt", "Für lange Dateien lieber 'less'."),
        ("sudo: als Chef ausführen", "🔑 Wie der Generalschlüssel.", "👑 Wie kurz die Krone aufsetzen.", "sudo apt update", "Nur nutzen, wenn du den Befehl verstehst."),
    ],
    "🪟 Windows": [
        ("Task-Manager: wer arbeitet gerade?", "👔 Wie der Chef, der alle Mitarbeiter sieht.", "📊 Wie ein Fitness-Tracker für den PC.", "Strg + Umschalt + Esc", "Keine Prozesse beenden, die du nicht kennst."),
        ("Explorer: deine Dateien", "🗄️ Wie ein Aktenschrank.", "🧭 Wie ein Wegweiser durch den PC.", "Windows-Taste + E", "Lösche nichts im Ordner 'Windows'."),
        ("Sperren: Bildschirm abschließen", "🔒 Wie die Haustür abschließen.", "🙈 Wie ein Tagebuch zuklappen.", "Windows-Taste + L", "Immer sperren, wenn du weggehst."),
        ("ipconfig: Netzwerk ansehen", "🔎 Wie auf das eigene Klingelschild schauen.", "📋 Wie ein Steckbrief fürs Netz.", "ipconfig /all", "In 'cmd' oder PowerShell tippen."),
        ("sfc: Windows reparieren", "🩺 Wie ein Gesundheitscheck.", "🧰 Wie der Handwerker fürs System.", "sfc /scannow", "Als Administrator starten."),
        ("Updates: Lücken schließen", "🩹 Wie Pflaster auf Löcher.", "🔧 Wie der TÜV fürs System.", "Einstellungen → Windows Update", "Updates nicht ewig aufschieben."),
    ],
    "🔒 Cybersecurity": [
        ("Starkes Passwort", "🔐 Wie ein gutes Fahrradschloss.", "🪥 Wie eine Zahnbürste: nicht teilen.", "Vier-Wörter-Satz + Zahl, für jede Seite anders", "Ein Passwort-Manager hilft beim Merken."),
        ("Zwei-Faktor-Anmeldung", "🚪 Wie Schloss plus Türkette.", "🏦 Wie Karte plus PIN.", "Passwort + Code aus der Authenticator-App", "Den Code niemals weitergeben."),
        ("Phishing erkennen", "🎣 Wie ein Köder am Haken.", "🎭 Wie ein Betrüger in Uniform.", "Absender und Link-Adresse genau lesen", "Zeitdruck ist ein Warnzeichen."),
        ("Backup", "📸 Wie eine Kopie der Familienfotos bei Oma.", "🛟 Wie ein Rettungsring.", "3 Kopien, 2 Speicherarten, 1 an anderem Ort", "Testen, ob man es zurückspielen kann."),
        ("Firewall", "💂 Wie ein Türsteher.", "🧱 Wie eine Brandschutzmauer.", "Windows-Sicherheit → Firewall", "Nicht ausschalten, um 'kurz was zu testen'."),
        ("Verschlüsselung", "✉️ Wie ein Brief in Geheimschrift.", "🧳 Wie ein abgeschlossener Koffer.", "https://  statt  http://", "Das Schloss heißt nicht, dass die Seite ehrlich ist."),
        ("Updates", "🩹 Wie Flicken auf Löcher.", "💉 Wie eine Impfung.", "Automatische Updates einschalten", "Auch Handy und Router aktualisieren."),
        ("Erlaubnis zählt", "🏠 Fremde Häuser betritt man nicht.", "📬 Fremde Post öffnet man nicht.", "Nur eigene Geräte oder mit schriftlicher Erlaubnis testen", "Alles andere ist strafbar."),
    ],
}

# Weitere Lektionen: Titel | Vergleich 1 | Vergleich 2 | Beispiel | Darauf achten (⏎ = neue Zeile, ¦ = |)
MEHR = {
    "🌐 Netzwerke": r"""
LAN und WLAN: Kabel oder Funk|🔌 LAN ist wie ein eigenes Wasserrohr.|📻 WLAN ist wie Radio: Alle in der Nähe hören mit.|LAN = Kabel⏎WLAN = Funk|WLAN immer mit WPA2 oder WPA3 schützen.
Subnetzmaske: wer wohnt in meiner Straße?|🏘️ Wie die Grenze eines Wohnviertels.|📮 Wie die Postleitzahl.|255.255.255.0  =  /24|Bei /24 passen 254 Geräte ins Netz.
IPv4 und IPv6|🔢 IPv4 ist wie kurze Telefonnummern, die ausgehen.|♾️ IPv6 hat Nummern für fast alles.|192.168.0.5⏎2001:db8::1|IPv6 nutzt Buchstaben a bis f und Doppelpunkte.
TCP und UDP|✉️ TCP ist ein Einschreiben mit Bestätigung.|📣 UDP ist ein Zuruf über den Hof.|TCP: Webseiten, Mail⏎UDP: Spiele, Videoanrufe|UDP ist schneller, kann aber Pakete verlieren.
HTTP und HTTPS|📬 HTTP ist eine Postkarte.|🔒 HTTPS ist ein verschlossener Brief.|https://example.com|Passwörter nur über HTTPS eingeben.
NAT: eine Adresse für alle|🏢 Wie eine Firma mit einer Hauptnummer und Durchwahlen.|🛎️ Wie ein Portier, der Pakete verteilt.|innen: 192.168.x.x⏎außen: eine öffentliche IP|NAT ersetzt keine Firewall.
VPN: ein Tunnel|🚇 Wie ein Tunnel durch eine belebte Stadt.|🧳 Wie ein blickdichter Koffer.|PC ══ Tunnel ══ Firmennetz|Der VPN-Anbieter sieht deinen Verkehr.
tracert: welchen Weg nimmt das Paket?|🗺️ Wie eine Paketverfolgung.|🚉 Wie alle Haltestellen aufzählen.|tracert example.com    (Windows)⏎traceroute example.com (Linux)|Sternchen heißt: Station antwortet nicht.
OSI-Modell: 7 Schichten|🍰 Wie eine Torte mit 7 Lagen.|🏭 Wie ein Fließband mit 7 Stationen.|1 Bitübertragung, 2 Sicherung, 3 Vermittlung,⏎4 Transport, 5 Sitzung, 6 Darstellung, 7 Anwendung|Beim Fehlersuchen unten anfangen: Steckt das Kabel?
""",
    "🐧 Linux": r"""
man: die Anleitung|📕 Wie ein Beipackzettel.|🙋 Wie den Lehrer fragen.|man ls|Mit q verlässt du die Anleitung.
touch: leere Datei anlegen|📄 Wie ein leeres Blatt hinlegen.|👆 Wie kurz antippen.|touch notiz.txt|Gibt es die Datei schon, ändert sich nur die Zeit.
nano: Text bearbeiten|✏️ Wie ein Notizblock im Terminal.|📝 Wie ein Mini-Editor.|nano notiz.txt|Speichern: Strg+O, Beenden: Strg+X.
grep: Text suchen|🔍 Wie eine Lupe.|🧲 Wie ein Magnet für Wörter.|grep "Fehler" log.txt|-i ignoriert Groß und Klein.
find: Dateien suchen|🕵️ Wie ein Detektiv.|🧭 Wie Suchen im ganzen Haus.|find . -name "*.txt"|Der Punkt heißt: ab diesem Ordner.
chmod: Rechte ändern|🔑 Wie Schlüssel verteilen.|🚧 Wie Schilder 'Zutritt nur für ...'.|chmod 644 datei.txt|777 gibt jedem alles: vermeiden.
ps und top: laufende Programme|👔 Wie die Anwesenheitsliste.|📊 Wie ein Puls-Messer.|ps aux⏎top|q beendet top.
kill: Programm beenden|🔌 Wie den Stecker ziehen.|🛑 Wie die Stopp-Taste.|kill 1234|1234 ist die Prozessnummer (PID).
apt: Programme installieren|🛒 Wie ein App Store für das Terminal.|📦 Wie ein Paketdienst.|sudo apt update⏎sudo apt install nano|Gilt für Debian und Ubuntu.
¦ (Pipe): Befehle verbinden|🚰 Wie ein Rohr von einem Topf in den nächsten.|🏭 Wie ein Fließband.|ls -la ¦ grep txt|Der linke Befehl füttert den rechten.
""",
    "🪟 Windows": r"""
Eingabeaufforderung und PowerShell|⌨️ Wie mit dem PC per Text chatten.|🧙 Wie Zaubersprüche.|Windows-Taste, dann 'powershell' tippen|Keine Befehle aus dem Internet blind einfügen.
Screenshot|📸 Wie ein Foto vom Bildschirm.|✂️ Wie mit der Schere ausschneiden.|Windows-Taste + Umschalt + S|Vor dem Verschicken auf private Daten prüfen.
Kopieren und Einfügen|🖨️ Wie ein Fotokopierer.|📋 Wie ein Klemmbrett.|Strg + C, Strg + V|Strg + X schneidet aus.
Zwischenablage-Verlauf|🗂️ Wie ein Stapel der letzten Zettel.|🧠 Wie ein Gedächtnis fürs Kopieren.|Windows-Taste + V|Nicht für Passwörter benutzen.
Geräte-Manager|🧰 Wie das Inventar aller Teile.|🩻 Wie ein Röntgenbild des PCs.|Rechtsklick auf Start → Geräte-Manager|Gelbes Zeichen heißt: Treiber-Problem.
Ereignisanzeige|📔 Wie das Tagebuch des PCs.|🎥 Wie eine Überwachungskamera für Fehler.|Windows-Taste + R → eventvwr|Nicht jede Warnung ist schlimm.
Benutzerkonten und Rechte|🏠 Wie Eltern und Gäste im Haus.|🎫 Wie normale und VIP-Tickets.|Einstellungen → Konten|Im Alltag nicht als Administrator arbeiten.
Datenträgerbereinigung|🧹 Wie Frühjahrsputz.|🗑️ Wie den Müll rausbringen.|Windows-Taste + R → cleanmgr|Vorher den Ordner Downloads prüfen.
tasklist und taskkill|📋 Wie eine Anwesenheitsliste.|🛑 Wie jemanden nach Hause schicken.|tasklist⏎taskkill /IM notepad.exe|Nicht Gespeichertes kann verloren gehen.
""",
    "🔒 Cybersecurity": r"""
Malware: Sammelwort für Schadprogramme|🦠 Wie verschiedene Krankheiten.|🧟 Wie ungebetene Gäste.|Virus, Wurm, Trojaner, Ransomware|Nur aus offiziellen Quellen installieren.
Social Engineering|🎭 Wie ein falscher Handwerker an der Tür.|📞 Wie ein Anruf 'Ich bin vom Support'.|Zurückrufen unter der bekannten Nummer|Der Mensch ist oft das Ziel, nicht der PC.
Öffentliches WLAN|☕ Wie laut im Café telefonieren.|🚏 Wie ein offenes Tagebuch an der Haltestelle.|Kein Online-Banking ohne Schutz|Automatisches Verbinden ausschalten.
Passwort-Hash|🥤 Wie ein Smoothie: nicht zurück zum Obst.|👆 Wie ein Fingerabdruck.|Passwort → Hash → gespeichert|Gute Seiten speichern nie das Klartext-Passwort.
Least Privilege: nur nötige Rechte|🗝️ Der Praktikant bekommt nicht den Tresorschlüssel.|🎟️ Ein Ticket nur für einen Saal.|Konto ohne Admin-Rechte|Rechte regelmäßig wieder entziehen.
CIA: die drei Schutzziele|🤫 Vertraulich: nur Befugte lesen.|🧾 Integrität und Verfügbarkeit: unverändert und erreichbar.|Confidentiality, Integrity, Availability|Kommt oft in Prüfungen und Gesprächen vor.
DSGVO: Datenschutz|🚪 Wie Privatsphäre in der eigenen Wohnung.|📇 Wie: frag, bevor du meine Nummer weitergibst.|Nur Daten sammeln, die man braucht|Auch für eine eigene Webseite wichtig.
Was tun bei einem Vorfall?|🚒 Wie bei Feuer: Ruhe und Plan.|🩹 Wie Erste Hilfe.|Netz trennen → Bescheid sagen → Passwörter ändern|Nichts vertuschen, sofort melden.
""",
    "🖥️ Hardware": r"""
CPU: der Prozessor|🧠 Wie das Gehirn.|👨‍🍳 Wie der Chefkoch.|z. B. 8 Kerne, 3,5 GHz|Ohne Kühler überhitzt sie.
RAM: Arbeitsspeicher|🪑 Wie die Größe deines Schreibtischs.|💭 Wie das Kurzzeitgedächtnis.|8 GB, 16 GB, 32 GB|Strom aus: alles weg.
SSD und HDD|📚 HDD ist eine Bibliothek, in der jemand laufen muss.|⚡ SSD: Das Buch springt dir in die Hand.|HDD: drehende Scheibe⏎SSD: Speicherchips|Beide brauchen Backups.
Mainboard|🦴 Wie das Skelett.|🏙️ Wie das Straßennetz einer Stadt.|Sockel, RAM-Plätze, Anschlüsse|Die CPU muss zum Sockel passen.
Netzteil|❤️ Wie das Herz.|⛽ Wie eine Tankstelle.|z. B. 550 Watt|Niemals öffnen: gefährliche Spannung.
Grafikkarte (GPU)|🎨 Wie ein Team von tausend Malern.|💪 Wie Extra-Muskeln.|Spiele, Video, KI|Braucht oft eigenen Stromstecker.
Kühlung|❄️ Wie Schwitzen.|🌬️ Wie ein Fenster auf.|Lüfter + Wärmeleitpaste|Staub regelmäßig entfernen.
BIOS / UEFI|⏰ Wie der Wecker des PCs.|🧾 Wie die Checkliste vor dem Start.|Beim Einschalten oft Entf oder F2|Nur ändern, wenn du weißt, was du tust.
Anschlüsse|🔌 Wie Türen am Haus.|🧩 Jede Form hat ihren Zweck.|USB-C, HDMI, LAN, Audio|Nichts mit Gewalt reinstecken.
EVA-Prinzip|🍝 Zutaten rein, kochen, Essen raus.|🏭 Rohstoff, Maschine, Produkt.|Eingabe → Verarbeitung → Ausgabe|Klassische Prüfungsfrage.
""",
}

for seite, text in MEHR.items():
    for zeile in text.strip().split("\n"):
        teile = [t.replace("⏎", "\n").replace("¦", "|") for t in zeile.split("|")]
        THEMEN_SEITEN.setdefault(seite, []).append(tuple(teile))


def mini_quiz(seite):
    """5 Fragen am Ende einer Themenseite."""
    thema = seite.split(" ", 1)[1]
    passend = [f for f in alle_fragen() if f["thema"] == thema]
    if not passend:
        return
    st.subheader("🧩 Teste dich: 5 Fragen")
    nr = st.session_state.get(f"quiz_nr_{thema}", 0)
    runde = random.Random(f"{thema}-{nr}").sample(passend, 5)
    punkte, beantwortet = 0, 0
    for i, f in enumerate(runde):
        antworten = random.Random(i + nr).sample(f["antworten"], len(f["antworten"]))
        wahl = st.radio(f"**{i + 1}.** {f['frage']}", antworten, index=None, key=f"q{thema}{nr}-{i}")
        if wahl:
            beantwortet += 1
            if wahl == f["richtig"]:
                punkte += 1
                st.success("Richtig! 😺")
            else:
                st.error(f"Richtig ist: {f['richtig']}")
    if beantwortet == 5:
        st.info(f"Du hast {punkte} von 5 Punkten. 🐾")
    st.button("🔄 Neue Fragen", key=f"neu{thema}", on_click=lambda: st.session_state.update({f"quiz_nr_{thema}": nr + 1}))


FAKTEN = [
    "🐛 'Bug' heißt Käfer: 1947 klebte eine echte Motte in einem Computer.",
    "💾 Das Speichern-Symbol ist eine Diskette.",
    "🐍 Python ist nach der Comedy-Gruppe Monty Python benannt.",
    "🐧 Das Linux-Maskottchen ist ein Pinguin namens Tux.",
    "🔢 1 Byte sind 8 Bit.",
    "🌐 Das World Wide Web wurde um 1990 am CERN erfunden.",
    "⌨️ Mit Strg + Z machst du fast alles rückgängig (Mac: Cmd + Z).",
]


def neuer_tipp():
    f = random.choice(alle_fragen())
    st.session_state.ecke = dict(fakt=random.choice(FAKTEN), frage=f["frage"],
                                 antworten=random.sample(f["antworten"], len(f["antworten"])),
                                 richtig=f["richtig"])
    st.session_state.pop("ecke_antwort", None)


SPICKZETTEL = {
    "🐍 Python": 'print("Hallo")\nname = input("Name? ")\nzahl = int("5")\n\nif zahl > 3:\n    print("groß")\n\nfor i in range(5):\n    print(i)\n\nwhile zahl > 0:\n    zahl -= 1\n\ndef plus(a, b):\n    return a + b\n\nliste = [1, 2, 3]\nliste.append(4)\nd = {"name": "Mia"}',
    "🐧 Linux": "pwd\nls -la\ncd ordner\nmkdir neu\ntouch datei.txt\ncp a b\nmv a b\nrm datei   # endgültig!\ncat datei\ngrep wort datei\nman ls",
    "🪟 Windows": "cd ordner\ndir\nmkdir neu\ncopy a b\nmove a b\ndel datei\nipconfig /all\ntasklist\nsfc /scannow",
    "🌐 Netzwerk": "ping example.com\ntracert example.com\nnslookup example.com\n\n80  HTTP\n443 HTTPS\n22  SSH\n53  DNS\n25  SMTP",
    "▶️ Projekt": "streamlit run app.py\npip install paketname\ngit status\ngit add .\ngit commit -m \"Text\"\ngit push",
}


def spickzettel():
    wahl = st.selectbox("Thema", list(SPICKZETTEL), key="spick")
    st.code(SPICKZETTEL[wahl], language="python" if wahl == "🐍 Python" else "bash")


def lern_ecke():
    """Rechte Spalte: Fakt und Mini-Frage."""
    if "ecke" not in st.session_state:
        neuer_tipp()
    e = st.session_state.ecke
    with st.container(border=True, key="ecke"):
        st.markdown("### 📚 Lern-Ecke")
        st.write(e["fakt"])
        st.divider()
        st.markdown(f"**Mini-Frage:** {e['frage']}")
        wahl = st.radio("Antwort", e["antworten"], index=None, key="ecke_antwort", label_visibility="collapsed")
        if wahl == e["richtig"]:
            st.success("Richtig! 😺")
        elif wahl:
            st.error(f"Richtig ist: {e['richtig']}")
        st.button("🔄 Neuer Tipp", on_click=neuer_tipp)
