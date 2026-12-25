# Alle Fragen für das Spiel.
# Aus jedem Paar (Begriff | Bedeutung) werden zwei Fragen: hin und zurück.
# Dazu kommen Rechen- und Code-Fragen.
import random

PYTHON = """
print|zeigt etwas auf dem Bildschirm an
input|wartet auf eine Eingabe vom Benutzer
if|führt Code nur aus, wenn etwas stimmt
else|läuft, wenn die Bedingung davor nicht stimmt
elif|prüft eine weitere Bedingung nach if
for|wiederholt etwas für jedes Element
while|wiederholt, solange etwas stimmt
def|baut eine eigene Funktion
return|gibt ein Ergebnis aus einer Funktion zurück
break|bricht eine Schleife ab
continue|springt zur nächsten Runde der Schleife
import|holt ein Modul dazu
len|zählt, wie lang etwas ist
range|erzeugt eine Zahlenreihe
int|macht daraus eine ganze Zahl
str|macht daraus Text
float|macht daraus eine Kommazahl
bool|macht daraus Wahr oder Falsch
list|macht daraus eine Liste
dict|speichert Paare aus Schlüssel und Wert
type|zeigt, welche Art von Wert etwas ist
append|hängt ein Element an eine Liste an
pop|nimmt ein Element aus der Liste heraus und gibt es zurück
sort|sortiert eine Liste
reverse|dreht die Reihenfolge einer Liste um
upper|macht alle Buchstaben groß
lower|macht alle Buchstaben klein
split|zerschneidet Text in Teile
join|klebt Teile zu einem Text zusammen
replace|tauscht Textstücke aus
strip|entfernt Leerzeichen am Anfang und Ende
sum|zählt alle Zahlen zusammen
max|findet den größten Wert
min|findet den kleinsten Wert
abs|macht eine Zahl positiv
round|rundet eine Zahl
open|öffnet eine Datei
try|probiert Code aus, der schiefgehen kann
except|fängt einen Fehler ab
class|beschreibt einen Bauplan für Objekte
and|beides muss stimmen
or|mindestens eins muss stimmen
not|dreht Wahr und Falsch um
True|bedeutet Wahr
False|bedeutet Falsch
None|bedeutet: kein Wert
#|startet einen Kommentar
==|prüft, ob zwei Werte gleich sind
=|speichert einen Wert in einer Variable
!=|prüft, ob zwei Werte verschieden sind
%|gibt den Rest einer Teilung
//|teilt und schneidet die Nachkommastellen ab
**|rechnet hoch (Potenz)
"""

NETZWERKE = """
IP-Adresse|die Adresse eines Geräts im Netzwerk
MAC-Adresse|die feste Hardware-Kennung einer Netzwerkkarte
Router|verbindet verschiedene Netzwerke
Switch|verbindet Geräte im selben Netz und leitet gezielt weiter
Hub|schickt alle Daten einfach an jeden Anschluss
Access Point|bringt Geräte per Funk ins Netzwerk
Modem|verbindet das Heimnetz mit der Leitung des Anbieters
DNS|übersetzt Namen in IP-Adressen
DHCP|verteilt IP-Adressen automatisch
LAN|ein Netzwerk in einem kleinen Bereich, etwa zu Hause
WAN|ein Netzwerk über große Entfernungen
WLAN|ein lokales Netzwerk ohne Kabel
VPN|ein verschlüsselter Tunnel durch ein fremdes Netz
HTTP|überträgt Webseiten unverschlüsselt
HTTPS|überträgt Webseiten verschlüsselt
FTP|ein altes Protokoll zum Übertragen von Dateien
SSH|steuert einen entfernten Rechner verschlüsselt
SMTP|verschickt E-Mails
IMAP|holt E-Mails ab und lässt sie auf dem Server
TCP|überträgt Daten zuverlässig mit Bestätigung
UDP|überträgt Daten schnell ohne Bestätigung
ping|prüft, ob ein Gerät antwortet
traceroute|zeigt den Weg der Daten durchs Netz
Gateway|der Ausgang aus dem eigenen Netz
Subnetzmaske|trennt Netzteil und Geräteteil einer IP-Adresse
Port|die Türnummer für einen Dienst auf einem Rechner
Port 80|die übliche Tür für HTTP
Port 443|die übliche Tür für HTTPS
Port 22|die übliche Tür für SSH
Port 25|die übliche Tür für SMTP
Port 53|die übliche Tür für DNS
127.0.0.1|zeigt immer auf den eigenen Rechner
IPv4|Adressen mit 32 Bit
IPv6|Adressen mit 128 Bit
NAT|viele Geräte teilen sich eine öffentliche IP-Adresse
Server|ein Rechner, der Dienste anbietet
Client|ein Gerät, das Dienste anfragt
Bandbreite|wie viele Daten pro Sekunde durchpassen
Latenz|die Verzögerung, bis Daten ankommen
Patchkabel|ein kurzes Netzwerkkabel zum Verbinden
Glasfaser|überträgt Daten mit Licht
RJ45|der übliche Stecker am Netzwerkkabel
SSID|der Name eines Funknetzes
Cloud|Rechner und Speicher, die man über das Internet nutzt
URL|die vollständige Adresse einer Webseite
"""

LINUX = """
ls|zeigt die Dateien in einem Ordner
cd|wechselt den Ordner
pwd|zeigt, in welchem Ordner man ist
mkdir|legt einen neuen Ordner an
rmdir|löscht einen leeren Ordner
rm|löscht Dateien
cp|kopiert Dateien
mv|verschiebt oder benennt um
touch|legt eine leere Datei an
cat|zeigt den Inhalt einer Datei
less|zeigt eine Datei seitenweise
head|zeigt die ersten Zeilen
tail|zeigt die letzten Zeilen
grep|sucht Text in Dateien
find|sucht Dateien
chmod|ändert die Zugriffsrechte
chown|ändert den Besitzer
sudo|führt etwas mit Admin-Rechten aus
apt|installiert Programme unter Debian und Ubuntu
man|zeigt die Anleitung zu einem Befehl
ps|listet laufende Prozesse auf
top|zeigt Prozesse live mit Auslastung
kill|beendet einen Prozess
df|zeigt den freien Speicherplatz der Laufwerke
du|zeigt, wie groß Ordner sind
tar|packt Dateien in ein Archiv
echo|gibt einen Text aus
whoami|zeigt den eigenen Benutzernamen
passwd|ändert das Passwort
clear|räumt das Terminal auf
history|zeigt die früheren Befehle
nano|ein einfacher Texteditor im Terminal
reboot|startet den Rechner neu
curl|ruft eine Internetadresse ab
"""

WINDOWS = """
Strg + C|kopieren
Strg + V|einfügen
Strg + X|ausschneiden
Strg + Z|rückgängig machen
Strg + A|alles markieren
Strg + S|speichern
Strg + P|drucken
Strg + F|suchen
Alt + Tab|zwischen Fenstern wechseln
Alt + F4|das Fenster schließen
Windows + L|den Bildschirm sperren
Windows + E|den Explorer öffnen
Windows + D|den Desktop zeigen
Windows + R|das Ausführen-Fenster öffnen
Strg + Shift + Esc|den Task-Manager öffnen
ipconfig|die eigene IP-Adresse anzeigen
tasklist|laufende Prozesse in der Eingabeaufforderung auflisten
taskkill|einen Prozess in der Eingabeaufforderung beenden
chkdsk|ein Laufwerk auf Fehler prüfen
sfc /scannow|beschädigte Systemdateien reparieren
Geräte-Manager|Hardware und Treiber verwalten
Ereignisanzeige|Protokolle und Fehler nachlesen
Active Directory|Benutzer und Computer zentral verwalten
NTFS|das übliche Dateisystem von Windows
BitLocker|ein Laufwerk verschlüsseln
"""

SICHERHEIT = """
Phishing|gefälschte Nachrichten, die Daten stehlen sollen
Malware|der Oberbegriff für Schadprogramme
Virus|Schadcode, der sich an andere Dateien hängt
Wurm|Schadcode, der sich selbst im Netz verbreitet
Trojaner|ein Schadprogramm, das sich als nützlich tarnt
Ransomware|sperrt Daten und verlangt Lösegeld
Spyware|spioniert den Benutzer heimlich aus
Keylogger|zeichnet Tastatureingaben auf
Firewall|filtert, was ins Netz rein und raus darf
Virenscanner|sucht nach bekannten Schadprogrammen
Backup|eine Sicherheitskopie der Daten
Verschlüsselung|macht Daten ohne Schlüssel unlesbar
2FA|ein zweiter Nachweis beim Anmelden
Passwort-Manager|merkt sich viele starke Passwörter
Update|schließt Lücken und behebt Fehler
Social Engineering|Menschen austricksen, um an Zugang zu kommen
DDoS|einen Dienst mit Anfragen überfluten
Brute Force|alle Passwörter durchprobieren
Zero-Day|eine Lücke, für die es noch keinen Fix gibt
Man-in-the-Middle|jemand hängt heimlich zwischen zwei Gesprächspartnern
Botnetz|viele gekaperte Rechner, die ferngesteuert werden
Penetrationstest|ein erlaubter Angriff, um Lücken zu finden
Hashwert|ein digitaler Fingerabdruck von Daten
Zertifikat|bestätigt die Echtheit einer Webseite
Spam|unerwünschte Massen-E-Mails
Authentifizierung|prüfen, wer jemand ist
Autorisierung|festlegen, was jemand darf
Datenschutz|der Schutz von Daten über Personen
Vertraulichkeit|nur Berechtigte dürfen die Daten lesen
Integrität|die Daten wurden nicht unbemerkt verändert
Verfügbarkeit|Systeme und Daten sind nutzbar, wenn man sie braucht
Sandbox|ein abgeschotteter Bereich zum sicheren Ausprobieren
Log-Datei|ein Protokoll darüber, was passiert ist
SQL-Injection|Datenbank-Befehle in ein Eingabefeld schmuggeln
"""

THEMEN = {
    "Python": PYTHON,
    "Netzwerke": NETZWERKE,
    "Linux": LINUX,
    "Windows": WINDOWS,
    "Cybersecurity": SICHERHEIT,
}


def paare(text):
    return [zeile.rsplit("|", 1) for zeile in text.strip().splitlines()]


def code(text):
    # Code-Zeichen so anzeigen, wie sie sind
    return f"`{text}`"


def alle_fragen():
    zufall = random.Random(1)  # immer dieselbe Sammlung
    fragen = []

    def neu(thema, frage, richtig, falsche):
        antworten = [richtig] + list(falsche)
        fragen.append({"thema": thema, "frage": frage,
                       "antworten": antworten, "richtig": richtig})

    for thema, text in THEMEN.items():
        liste = paare(text)
        for begriff, bedeutung in liste:
            andere = [p for p in liste if p[0] != begriff]
            neu(thema, f"Was bedeutet {code(begriff)}?", bedeutung,
                [p[1] for p in zufall.sample(andere, 2)])
            neu(thema, f"Welcher Begriff passt: „{bedeutung}“?", code(begriff),
                [code(p[0]) for p in zufall.sample(andere, 2)])

    def zahl(thema, frage, richtig, falsche):
        wahl = []
        for f in list(falsche) + [richtig + 1, richtig + 2, richtig + 3]:
            if f != richtig and f >= 0 and f not in wahl:
                wahl.append(f)
        neu(thema, frage, code(richtig), [code(f) for f in wahl[:2]])

    def paarliste(anzahl, von, bis):
        alle = [(a, b) for a in range(von, bis) for b in range(von, bis) if a != b]
        return zufall.sample(alle, anzahl)

    for a, b in paarliste(20, 3, 20):
        zahl("Python", f"Was kommt raus? `print({a} + {b})`", a + b, [a * b, a + b - 1])
    for a, b in paarliste(20, 2, 13):
        zahl("Python", f"Was kommt raus? `print({a} * {b})`", a * b, [a + b, a * b + a])
    for a, b in paarliste(20, 3, 25):
        zahl("Python", f"Was kommt raus? `print({a * b + a // 2} % {b})`",
             (a * b + a // 2) % b, [(a * b + a // 2) // b, b])
    for a, b in paarliste(15, 2, 12):
        zahl("Python", f"Was kommt raus? `print({a * b + 1} // {b})`",
             (a * b + 1) // b, [(a * b + 1) % b, a * b])

    woerter = ["Router", "Netz", "Server", "Python", "Kabel", "Passwort", "Linux",
               "Maus", "Firewall", "Tastatur", "Cloud", "Datenbank", "WLAN",
               "Terminal", "Computer"]
    for w in woerter:
        zahl("Python", f'Was kommt raus? `print(len("{w}"))`', len(w), [len(w) - 1, len(w) + 1])

    for n in range(2, 12):
        zahl("Python", f"Wie oft läuft `for i in range({n})`?", n, [n - 1, n + 1])

    for n in zufall.sample(range(2, 64), 30):
        zahl("Netzwerke", f"Welche Dezimalzahl ist binär `{n:b}`?", n, [n - 2, n + 4])
    for n in zufall.sample(range(2, 64), 20):
        richtig = f"{n:b}"
        neu("Netzwerke", f"Wie schreibt man `{n}` binär?", code(richtig),
            [code(f"{n + 1:b}"), code(f"{n - 1:b}")])

    return fragen
