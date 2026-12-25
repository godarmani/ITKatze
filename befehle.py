# Alle Python-Befehle. Jede Zeile: Name § Vergleich 1 § Vergleich 2 § Code (⏎ = neue Zeile) § Darauf achten

GRUNDWOERTER = """
False § 🔦 Wie ein Lichtschalter auf AUS. § ❌ Wie ein Kreuz bei 'stimmt nicht'. § licht_an = False⏎print(licht_an) § F groß schreiben
True § 💡 Wie ein Lichtschalter auf AN. § ✅ Wie ein Haken bei 'stimmt'. § licht_an = True⏎print(licht_an) § T groß schreiben
None § 📭 Wie ein leerer Briefkasten. § 🫙 Wie ein Glas ohne Inhalt. § geschenk = None⏎print(geschenk) § None ist nicht 0 und nicht ""
and § 🚗 Zum Fahren brauchst du Auto UND Führerschein. § 🥪 Ein Sandwich braucht Brot und Belag. § alter = 20⏎ausweis = True⏎print(alter >= 18 and ausweis) § Beides muss stimmen
or § 💳 Bezahlen mit Karte ODER bar. § 🚪 Rein durch Vordertür oder Hintertür. § print(False or True) § Eins reicht
not § 🔄 Wie ein Umkehrschalter. § 🙃 Das Gegenteil sagen. § regen = False⏎print(not regen) § Dreht True und False um
if § ☔ Wenn es regnet, nimmst du einen Schirm. § 🚦 Wenn die Ampel grün ist, fährst du. § wetter = "Regen"⏎if wetter == "Regen":⏎    print("Schirm") § Doppelpunkt und Einrücken
elif § 🍦 Kein Schoko? Dann vielleicht Vanille? § 🚌 Bus weg? Sonst wenn die Bahn kommt, nimm die. § note = 2⏎if note == 1:⏎    print("Super")⏎elif note == 2:⏎    print("Gut") § Nur nach einem if
else § 🏠 Sonst bleibst du zu Hause. § 🅱️ Der Plan B. § geld = 1⏎if geld > 5:⏎    print("Kino")⏎else:⏎    print("Sofa") § else hat keine Bedingung
for § 📬 Der Postbote geht jedes Haus nacheinander ab. § 🍽️ Jeden Teller einzeln spülen. § for tier in ["Katze", "Hund"]:⏎    print(tier) § Zeile darunter einrücken
while § 🍜 Iss, solange Suppe da ist. § ⏰ Der Wecker klingelt, bis du ihn ausmachst. § x = 3⏎while x > 0:⏎    print(x)⏎    x = x - 1 § Sonst läuft es ewig (control + C)
break § 🛑 Notbremse im Zug. § 🔑 Schlüssel gefunden, also aufhören zu suchen. § for i in range(10):⏎    if i == 3:⏎        break⏎    print(i) § Nur in Schleifen
continue § ⏭️ Lied überspringen. § 🥒 Gurke rauspicken und weiteressen. § for i in range(5):⏎    if i == 2:⏎        continue⏎    print(i) § Springt zur nächsten Runde
pass § 🪑 Ein reservierter, leerer Stuhl. § 🚧 'Hier wird noch gebaut'. § def spaeter():⏎    pass § Macht absichtlich nichts
def § 📖 Ein Rezept aufschreiben. § 🔘 Einen eigenen Knopf bauen. § def hallo():⏎    print("Hi")⏎hallo() § Erst schreiben, dann aufrufen
return § 🥤 Der Automat gibt dir die Dose zurück. § 📦 Der Bote bringt das Ergebnis. § def doppelt(x):⏎    return x * 2⏎print(doppelt(4)) § Danach endet die Funktion
lambda § 📝 Ein Mini-Rezept auf einem Zettel. § ⚡ Eine Funktion zum Wegwerfen. § plus = lambda a, b: a + b⏎print(plus(2, 3)) § Nur eine Zeile
class § 🍪 Die Ausstechform für Kekse. § 📐 Der Bauplan für Häuser. § class Katze:⏎    laut = "Miau"⏎print(Katze().laut) § Name groß schreiben
import § 🧰 Einen Werkzeugkasten holen. § 📚 Ein Buch aus dem Regal nehmen. § import random⏎print(random.randint(1, 6)) § Steht ganz oben
from § 🔧 Nur den Hammer aus dem Kasten nehmen. § 🍕 Nur ein Stück Pizza nehmen. § from random import choice⏎print(choice(["a", "b"])) § from ... import ...
as § 🏷️ Einen Spitznamen geben. § 📇 Kurzwahl im Handy. § import random as r⏎print(r.randint(1, 6)) § Danach den Spitznamen benutzen
try § 🤸 Mit Netz turnen. § 🧪 Vorsichtig probieren. § try:⏎    print(10 / 0)⏎except ZeroDivisionError:⏎    print("Geht nicht") § Braucht except oder finally
except § 🥅 Das Netz, das dich auffängt. § 🩹 Das Pflaster, falls was passiert. § try:⏎    int("abc")⏎except ValueError:⏎    print("Keine Zahl") § Den Fehlernamen angeben
finally § 🧹 Aufräumen, egal wie die Party war. § 🚪 Tür abschließen, immer. § try:⏎    print("Los")⏎finally:⏎    print("Fertig") § Läuft immer
raise § 🚨 Selbst den Alarm drücken. § 🟥 Der Schiri zeigt Rot. § alter = -1⏎try:⏎    if alter < 0:⏎        raise ValueError("Unmöglich")⏎except ValueError as f:⏎    print(f) § Stoppt, wenn niemand es abfängt
assert § 🎫 Kontrolle am Eingang: ohne Ticket kein Zutritt. § ✔️ Kurz nachprüfen, ob der Herd aus ist. § x = 5⏎assert x > 0, "muss positiv sein" § Nur zum Testen
with § 🚿 Wasser an, danach automatisch wieder aus. § 🚪 Tür, die von selbst zufällt. § with open("notiz.txt", "w") as d:⏎    d.write("Hallo") § Datei wird selbst geschlossen
in § 🔍 Ist Milch im Kühlschrank? § 📋 Stehst du auf der Gästeliste? § print("a" in "Hallo") § Antwort ist True oder False
is § 👯 Ist es genau dieselbe Person? § 🔑 Derselbe Schlüssel, nicht nur ein gleicher. § x = None⏎print(x is None) § Für Werte nimm ==
del § 🗑️ Etwas in den Müll werfen. § ✂️ Einen Namen von der Liste streichen. § zahlen = [1, 2, 3]⏎del zahlen[0]⏎print(zahlen) § Danach ist es weg
global § 📢 Das Schwarze Brett für alle. § 🌍 Nicht mein Zettel, sondern der im Flur. § punkte = 0⏎def plus():⏎    global punkte⏎    punkte += 1⏎plus()⏎print(punkte) § Sparsam benutzen
nonlocal § 🏠 Die Sachen vom Zimmer eins weiter außen ändern. § 🪆 Die nächstgrößere Puppe anfassen. § def a():⏎    x = 1⏎    def b():⏎        nonlocal x⏎        x = 2⏎    b()⏎    print(x)⏎a() § Nur in Funktion in Funktion
yield § 🎟️ Nummernautomat: immer nur die nächste. § 📺 Serie: eine Folge, dann Pause. § def zaehlen():⏎    yield 1⏎    yield 2⏎for z in zaehlen():⏎    print(z) § Funktion merkt sich die Stelle
async § 👨‍🍳 Koch, der mehrere Töpfe nebenbei macht. § 🧺 Waschmaschine läuft, du machst was anderes. § import asyncio⏎async def hallo():⏎    print("Hi")⏎asyncio.run(hallo()) § Mit asyncio.run starten
await § ⏳ Warten, bis die Pizza da ist. § 🫖 Warten, bis das Wasser kocht. § import asyncio⏎async def tee():⏎    await asyncio.sleep(1)⏎    print("Fertig")⏎asyncio.run(tee()) § Nur in async-Funktionen
match § 📮 Briefe in Fächer sortieren. § 🎰 Automat: je Taste ein Getränk. § taste = 1⏎match taste:⏎    case 1:⏎        print("Cola")⏎    case _:⏎        print("Wasser") § Ab Python 3.10
case § 🗂️ Ein einzelnes Fach. § 🔢 Eine Taste am Automaten. § farbe = "rot"⏎match farbe:⏎    case "rot":⏎        print("Stopp") § Steht unter match
_ § 🤷 'Alles andere'. § 🧺 Der Korb für den Rest. § for _ in range(3):⏎    print("Miau") § Heißt: Wert ist egal
type § 🏷️ Ein neues Etikett für eine Datenart. § 📛 Ein Spitzname für einen Typ. § type Punkte = int⏎x: Punkte = 5⏎print(x) § Ab Python 3.12
lazy § 🛋️ Erst holen, wenn man es wirklich braucht. § 📦 Paket erst öffnen, wenn man was daraus will. § lazy import json⏎print(json.dumps([1])) § Erst ab Python 3.15
"""

FUNKTIONEN = """
print § 📢 Wie ein Lautsprecher am Bahnhof. § 🖨️ Wie ein Kassenzettel. § print("Hallo") § Text in Anführungszeichen
input § 🥙 'Mit alles?' und dann warten. § 🏧 Geldautomat wartet auf deine Eingabe. § name = input("Name? ")⏎print(name) § Antwort ist immer Text
len § 📏 Maßband. § 🧮 Eier im Karton zählen. § print(len("Katze")) § Leerzeichen zählen mit
int § 🔢 Text wird zur ganzen Zahl. § ✂️ Komma abschneiden. § print(int("5") + 1) § "abc" geht nicht
float § 🌡️ Zahl mit Komma wie beim Fieber. § 💶 Preis wie 1,99. § print(float("1.5")) § Punkt statt Komma
str § 🎁 Etwas als Text verpacken. § 📝 Zahl auf einen Zettel schreiben. § print("Alter: " + str(20)) § Nötig zum Verbinden mit +
bool § ⚖️ Ja-oder-Nein-Prüfer. § 🚥 Nur zwei Lampen. § print(bool(0), bool("Hi")) § 0 und leer sind False
complex § 🗺️ Punkt mit zwei Richtungen. § 🧲 Spezialzahl für Physik. § print(complex(2, 3)) § j statt i
list § 🛒 Einkaufszettel, den man ändern kann. § 🚃 Zug mit Waggons. § print(list("abc")) § Eckige Klammern
tuple § 🔒 Versiegelte Liste. § 🎂 Geburtsdatum: ändert sich nie. § print(tuple([1, 2])) § Nicht änderbar
dict § 📖 Wörterbuch: Wort und Bedeutung. § 📇 Kontakte: Name und Nummer. § d = dict(name="Mia")⏎print(d["name"]) § Zugriff über den Schlüssel
set § 🎒 Beutel ohne Doppelte. § 🃏 Sammelalbum ohne doppelte Karten. § print(set([1, 1, 2])) § Keine feste Reihenfolge
frozenset § 🧊 Eingefrorener Beutel. § 🖼️ Sammlung hinter Glas. § print(frozenset([1, 2])) § Nicht änderbar
frozendict § 🧊 Gedrucktes Wörterbuch. § 🪧 Schild mit festen Angaben. § print(frozendict(a=1)) § Erst ab Python 3.15
bytes § 📨 Daten als Nullen und Einsen. § 📡 Morsezeichen. § print(bytes("Hi", "utf-8")) § Kodierung angeben
bytearray § ✏️ Bytes mit Radiergummi. § 🧱 Bausteine zum Umbauen. § b = bytearray(b"Hi")⏎b[0] = 72⏎print(b) § Änderbar
memoryview § 🪟 Fenster in den Speicher. § 🔭 Anschauen ohne Kopie. § print(memoryview(b"abc")[0]) § Für große Daten
range § 🪜 Treppenstufen. § 🔢 Wartenummern. § print(list(range(3))) § Letzte Zahl fehlt
type § 🔬 Zeigt, was für ein Ding es ist. § 🏷️ Das Etikett lesen. § print(type(5)) § Gut bei Fehlersuche
isinstance § 🐱 Ist das eine Katze? § 🎫 Ist das das richtige Ticket? § print(isinstance(5, int)) § Antwort True/False
issubclass § 🌳 Gehört der Dackel zu den Hunden? § 👨‍👧 Ist es ein Kind dieser Familie? § print(issubclass(bool, int)) § Für Klassen
abs § 📐 Abstand ohne Minus. § 🧊 Minus 5 Grad: 5 Grad von null weg. § print(abs(-5)) § Immer positiv
round § 🛍️ 1,99 Euro sind etwa 2. § 🎯 Zur nächsten ganzen Zahl. § print(round(3.14159, 2)) § 2.5 wird 2
min § 🥉 Das billigste Angebot. § 🐜 Der Kleinste in der Reihe. § print(min(4, 1, 9)) § Geht auch mit Listen
max § 🥇 Der höchste Highscore. § 🦒 Der Größte in der Klasse. § print(max([4, 1, 9])) § Leere Liste gibt Fehler
sum § 🧾 Kassenbon zusammenrechnen. § 🐷 Sparschwein zählen. § print(sum([1, 2, 3])) § Nur Zahlen
pow § 🚀 Zahl mal sich selbst. § 📄 Papier immer wieder falten. § print(pow(2, 3)) § Wie 2 ** 3
divmod § 🍫 Schokolade teilen: pro Kind und Rest. § 🥚 Volle Kartons und übrige Eier. § print(divmod(7, 2)) § Gibt zwei Werte
sorted § 🗄️ Karten ordnen (neue Liste). § 🏃 Nach Größe aufstellen. § print(sorted([3, 1, 2])) § Original bleibt
reversed § ⏪ Video rückwärts. § 🥞 Stapel von oben nehmen. § print(list(reversed([1, 2, 3]))) § Mit list() anzeigen
enumerate § 🔢 Nummern an die Plätze kleben. § 🏁 Platz 1, 2, 3 ansagen. § for i, t in enumerate(["a", "b"], 1):⏎    print(i, t) § Sonst Start bei 0
zip § 🤐 Reißverschluss. § 👫 Tanzpaare bilden. § print(list(zip(["a", "b"], [1, 2]))) § Kürzere Liste bestimmt
map § 🏭 Fließband: jedes Teil gleich bearbeiten. § 🖌️ Alle Zäune gleich streichen. § print(list(map(str.upper, ["a", "b"]))) § Mit list() anzeigen
filter § ☕ Kaffeefilter. § 🚧 Türsteher. § print(list(filter(lambda x: x > 2, [1, 3, 5]))) § Nur True bleibt
any § 🙋 Meldet sich wenigstens einer? § 🔔 Klingelt irgendein Handy? § print(any([False, True])) § Eins reicht
all § 👨‍👩‍👧 Sind alle da? § ✅ Alle Haken gesetzt? § print(all([True, True])) § Alle müssen stimmen
iter § 👉 Finger auf die erste Seite legen. § 🎞️ Film einlegen. § it = iter([1, 2])⏎print(next(it)) § Zusammen mit next
next § 📖 Eine Seite umblättern. § 🎟️ 'Der Nächste bitte'. § it = iter("ab")⏎print(next(it), next(it)) § Am Ende kommt StopIteration
aiter § 👉 Lesezeichen für langsame Daten. § 📡 Sender einstellen. § async def g():⏎    yield 1⏎it = aiter(g())⏎print(type(it)) § Nur bei async
anext § ⏳ Nächste Folge, sobald sie da ist. § 📬 Auf den nächsten Brief warten. § import asyncio⏎async def g():⏎    yield 1⏎async def main():⏎    print(await anext(g()))⏎asyncio.run(main()) § Mit await
slice § 🍰 Stück Kuchen rausschneiden. § 🥖 Scheibe Brot. § print("Python"[slice(0, 2)]) § Wie [0:2]
chr § 🔤 Nummer wird Buchstabe. § ☎️ Code entschlüsseln. § print(chr(65)) § 65 ist A
ord § 🔢 Buchstabe wird Nummer. § 🏷️ Die Ausweisnummer eines Zeichens. § print(ord("A")) § Nur ein Zeichen
bin § 🤖 Computersprache 0 und 1. § 💡 Lampen an und aus. § print(bin(5)) § Beginnt mit 0b
oct § 🐙 Zählen mit 8 Fingern. § 🕷️ Nur Ziffern 0 bis 7. § print(oct(8)) § Beginnt mit 0o
hex § 🎨 Farbcodes wie #ff0000. § 🔠 Zählen bis F. § print(hex(255)) § Beginnt mit 0x
ascii § 🔡 Umlaute als Codes zeigen. § 🌐 Nur einfache Zeichen. § print(ascii("Müll")) § ü wird zu einem Code
repr § 🩻 Röntgenbild vom Wert. § 🔎 So zeigen, wie es im Code steht. § print(repr("Hi")) § Zeigt die Anführungszeichen
format § 💅 Hübsch anziehen. § 🧾 Preis mit zwei Stellen. § print(format(3.14159, ".2f")) § .2f = 2 Nachkommastellen
open § 📂 Ordner aufklappen. § 🚪 Tür zur Datei. § with open("t.txt", "w") as d:⏎    d.write("Hi") § "w" überschreibt alles
id § 🪪 Personalausweisnummer. § 📍 Sitzplatznummer im Speicher. § x = 5⏎print(id(x)) § Jedes Mal anders
hash § 👆 Fingerabdruck. § 🔖 Kurzes Erkennungszeichen. § print(hash("Katze")) § Kein Passwortschutz
callable § 🔘 Kann man da draufdrücken? § 📞 Kann man das anrufen? § print(callable(print)) § True bei Funktionen
dir § 🧰 In den Werkzeugkasten schauen. § 📜 Die Speisekarte. § print(dir("")) § Zeigt, was etwas kann
help § 🙋 Den Lehrer fragen. § 📕 Gebrauchsanweisung. § help(len) § Mit q schließen
vars § 🎒 Rucksack auskippen. § 📋 Steckbrief. § class A:⏎    pass⏎a = A()⏎a.x = 1⏎print(vars(a)) § Für Objekte
globals § 🏙️ Alles, was überall gilt. § 📢 Das ganze Schwarze Brett. § x = 1⏎print(globals()["x"]) § Selten nötig
locals § 🏠 Was in deinem Zimmer liegt. § 👖 Deine Hosentaschen. § def f():⏎    a = 1⏎    print(locals())⏎f() § Nur zum Anschauen
getattr § 🗃️ Schublade per Namen öffnen. § 🙏 'Gib mir deine Farbe'. § print(getattr("hi", "upper")()) § Name als Text
setattr § 🏷️ Neues Etikett aufkleben. § 🗄️ In eine Schublade legen. § class A:⏎    pass⏎a = A()⏎setattr(a, "x", 1)⏎print(a.x) § Name als Text
hasattr § 🔍 Hat das Auto ein Radio? § 🧐 Gibt es die Schublade? § print(hasattr("hi", "upper")) § True/False
delattr § ✂️ Etikett abreißen. § 🗑️ Schublade ausbauen. § class A:⏎    pass⏎a = A()⏎a.x = 1⏎delattr(a, "x") § Muss vorhanden sein
object § 👶 Der Ur-Opa aller Klassen. § 🧱 Der Grundbaustein. § print(object()) § Alles stammt davon ab
super § 👵 Oma fragen, wie es geht. § ☎️ Den Chef eine Ebene höher rufen. § class A:⏎    def hi(self):⏎        print("A")⏎class B(A):⏎    def hi(self):⏎        super().hi()⏎B().hi() § Nur in Klassen
property § 🌡️ Anzeige, die sich selbst berechnet. § 🪞 Sieht aus wie ein Wert, ist eine Funktion. § class K:⏎    @property⏎    def alter(self):⏎        return 3⏎print(K().alter) § Ohne () aufrufen
classmethod § 🏭 Frage an die Fabrik, nicht an ein Auto. § 📐 Der Bauplan selbst arbeitet. § class K:⏎    @classmethod⏎    def neu(cls):⏎        return cls()⏎print(K.neu()) § Erstes Wort: cls
staticmethod § 🧮 Taschenrechner im Büro. § 🪛 Werkzeug, das nur dort liegt. § class M:⏎    @staticmethod⏎    def plus(a, b):⏎        return a + b⏎print(M.plus(1, 2)) § Ohne self
sorted mit key § 📚 Bücher nach Dicke ordnen. § 🏷️ Nach Preisschild sortieren. § print(sorted(["aaa", "b"], key=len)) § key ohne ()
eval § 🧮 Text ausrechnen. § 📜 Zettel laut befolgen. § print(eval("2 + 3")) § GEFÄHRLICH: nie mit fremder Eingabe
exec § 🎭 Drehbuch ausführen. § 🤖 Befehle vom Zettel abarbeiten. § exec("x = 1; print(x)") § GEFÄHRLICH: nie mit fremder Eingabe
compile § 🔥 Teig vorbereiten, später backen. § 🌍 Vorab übersetzen. § c = compile("print(1)", "x", "exec")⏎exec(c) § Selten nötig
breakpoint § ⏸️ Pause-Taste. § 🔍 Anhalten und nachschauen. § x = 1⏎breakpoint()⏎print(x) § Weiter mit c
__import__ § 🚚 Werkzeugkasten per Namen liefern. § 🔩 Der Motor hinter import. § m = __import__("math")⏎print(m.pi) § Nimm lieber import
sentinel § 🚩 Ein eigenes Zeichen für 'nichts angegeben'. § 🪧 Platzhalter-Schild. § FEHLT = sentinel("FEHLT")⏎print(FEHLT) § Erst ab Python 3.15
"""

METHODEN_TEXT = r"""
upper § 📣 Laut rufen § 🔠 Feststelltaste an § s = "Hallo Welt"⏎print(s.upper()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
lower § 🤫 Flüstern § 🔡 alles klein § s = "Hallo Welt"⏎print(s.lower()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
capitalize § 🎩 Satzanfang groß § ✍️ Wie im Deutschheft § s = "Hallo Welt"⏎print(s.capitalize()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
title § 📰 Überschrift § 🎬 Filmtitel § s = "Hallo Welt"⏎print(s.title()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
swapcase § 🔄 Groß und klein tauschen § 🙃 Verkehrte Welt § s = "Hallo Welt"⏎print(s.swapcase()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
casefold § 🧽 Ganz glatt klein machen § ⚖️ Fair vergleichen § s = "Hallo Welt"⏎print("Straße".casefold()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
strip § ✂️ Ränder abschneiden § 🧹 Vorne und hinten fegen § s = "Hallo Welt"⏎print("  Hi  ".strip()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
lstrip § ⬅️ Nur links putzen § 🚪 Nur vor der Tür fegen § s = "Hallo Welt"⏎print("  Hi".lstrip()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
rstrip § ➡️ Nur rechts putzen § 🧵 Fadenende abschneiden § s = "Hallo Welt"⏎print("Hi  ".rstrip()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
split § 🔪 Brot in Scheiben § 🧩 Satz in Wörter § s = "Hallo Welt"⏎print(s.split()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
rsplit § 🔪 Von hinten schneiden § 🥖 Am Ende anfangen § s = "Hallo Welt"⏎print("a-b-c".rsplit("-", 1)) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
splitlines § 📄 Seite in Zeilen § 🎫 Abreißzettel § s = "Hallo Welt"⏎print("a\nb".splitlines()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
join § 🧵 Perlen auffädeln § 🔗 Kette bauen § s = "Hallo Welt"⏎print("-".join(["a", "b"])) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
partition § 🪓 Einmal in der Mitte teilen § 🥪 Vorne, Belag, hinten § s = "Hallo Welt"⏎print("a=b".partition("=")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
rpartition § 🪓 Am letzten Zeichen teilen § 📦 Dateiendung abtrennen § s = "Hallo Welt"⏎print("a.b.txt".rpartition(".")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
replace § 🖊️ Wort durchstreichen und neu § 🔁 Suchen und Ersetzen § s = "Hallo Welt"⏎print(s.replace("Welt", "du")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
find § 🔍 Wo steht es? § 🗺️ Schatzsuche § s = "Hallo Welt"⏎print(s.find("W")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
rfind § 🔙 Von hinten suchen § 👀 Das letzte Mal finden § s = "Hallo Welt"⏎print(s.rfind("l")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
index § 📍 Hausnummer nennen § 📖 Seitenzahl § s = "Hallo Welt"⏎print(s.index("a")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
rindex § 📍 Letzte Hausnummer § 🔚 Letzte Seite mit dem Wort § s = "Hallo Welt"⏎print(s.rindex("l")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
count § 🧮 Striche zählen § 🐑 Schafe zählen § s = "Hallo Welt"⏎print(s.count("l")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
startswith § 🚦 Fängt es so an? § 📞 Vorwahl prüfen § s = "Hallo Welt"⏎print(s.startswith("Ha")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
endswith § 🏁 Hört es so auf? § 🖼️ Endet auf .jpg? § s = "Hallo Welt"⏎print(s.endswith("elt")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isalpha § 🔤 Nur Buchstaben? § 🚫 Keine Zahlen drin? § s = "Hallo Welt"⏎print("abc".isalpha()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isdigit § 🔢 Nur Ziffern? § ☎️ Echte PIN? § s = "Hallo Welt"⏎print("123".isdigit()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isdecimal § 🔟 Nur 0 bis 9? § 🧾 Saubere Zahl? § s = "Hallo Welt"⏎print("42".isdecimal()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isnumeric § ➗ Irgendeine Zahlart? § ½ Auch Brüche § s = "Hallo Welt"⏎print("½".isnumeric()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isalnum § 🔠 Buchstaben oder Ziffern? § 🚘 Kennzeichen ohne Striche § s = "Hallo Welt"⏎print("ab1".isalnum()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isspace § ⬜ Nur Leerraum? § 📄 Leeres Blatt? § s = "Hallo Welt"⏎print("   ".isspace()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
islower § 🤫 Alles klein? § 🐜 Nur Kleine? § s = "Hallo Welt"⏎print("hi".islower()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isupper § 📣 Alles groß? § 🦒 Nur Große? § s = "Hallo Welt"⏎print("HI".isupper()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
istitle § 📰 Wie eine Überschrift? § 🎩 Jedes Wort mit Hut? § s = "Hallo Welt"⏎print("Hallo Welt".istitle()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isascii § 🇬🇧 Nur einfache Zeichen? § ⌨️ Ohne Umlaute? § s = "Hallo Welt"⏎print("abc".isascii()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isidentifier § 📛 Taugt als Variablenname? § 🪪 Erlaubter Name? § s = "Hallo Welt"⏎print("name1".isidentifier()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
isprintable § 🖨️ Alles druckbar? § 👀 Alles sichtbar? § s = "Hallo Welt"⏎print("Hi".isprintable()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
center § 🖼️ Bild in die Mitte § 🎯 Mittig stellen § s = "Hallo Welt"⏎print("Hi".center(10, "*")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
ljust § ⬅️ Links anlehnen § 📏 Rechts auffüllen § s = "Hallo Welt"⏎print("Hi".ljust(6, ".")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
rjust § ➡️ Rechts anlehnen § 💶 Preise untereinander § s = "Hallo Welt"⏎print("7".rjust(4)) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
zfill § 0️⃣ Nullen davor § 🕗 Uhrzeit 08 § s = "Hallo Welt"⏎print("7".zfill(3)) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
expandtabs § 📏 Tab wird Leerzeichen § 🪗 Auseinanderziehen § s = "Hallo Welt"⏎print("a\tb".expandtabs(4)) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
format § 📝 Lückentext ausfüllen § 💌 Serienbrief § s = "Hallo Welt"⏎print("Hi {}".format("Mia")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
format_map § 🗂️ Lücken aus einer Kartei § 📇 Formular aus Kontakten § s = "Hallo Welt"⏎print("Hi {n}".format_map({"n": "Mia"})) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
encode § 🔐 In Bytes verpacken § 📨 Versandfertig machen § s = "Hallo Welt"⏎print("Hi".encode()) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
maketrans § 🗝️ Geheimschrift-Tabelle § 📋 Tauschliste § s = "Hallo Welt"⏎print(str.maketrans("a", "4")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
translate § 🕵️ Mit der Tabelle verschlüsseln § 🔁 Zeichen tauschen § s = "Hallo Welt"⏎print(s.translate(str.maketrans("a", "4"))) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
removeprefix § 🏷️ Vorsilbe abmachen § ✂️ Anrede weg § s = "Hallo Welt"⏎print("TestDatei".removeprefix("Test")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
removesuffix § 🧦 Endung ausziehen § ✂️ .txt weg § s = "Hallo Welt"⏎print("a.txt".removesuffix(".txt")) § Das s. steht vor dem Befehl; der Text selbst bleibt unverändert
"""

METHODEN_LISTE = r"""
append § ➕ Hinten anstellen § 🚃 Waggon anhängen § l = [3, 1, 2]⏎l.append(4)⏎print(l) § Die Liste heißt hier l
extend § 🚌 Ganze Gruppe stellt sich an § 🔗 Zwei Züge koppeln § l = [3, 1, 2]⏎l.extend([4, 5])⏎print(l) § Die Liste heißt hier l
insert § 🙋 Vordrängeln an Platz X § 📑 Seite einschieben § l = [3, 1, 2]⏎l.insert(0, 9)⏎print(l) § Die Liste heißt hier l
remove § 🚮 Bestimmtes Ding rauswerfen § ✂️ Namen streichen § l = [3, 1, 2]⏎l.remove(1)⏎print(l) § Die Liste heißt hier l
pop § 🥞 Obersten Pfannkuchen nehmen § 🎈 Rausholen und behalten § l = [3, 1, 2]⏎print(l.pop(), l) § Die Liste heißt hier l
clear § 🧹 Alles ausräumen § 🗑️ Papierkorb leeren § l = [3, 1, 2]⏎l.clear()⏎print(l) § Die Liste heißt hier l
index § 📍 Auf welchem Platz? § 🔢 Spindnummer § l = [3, 1, 2]⏎print(l.index(1)) § Die Liste heißt hier l
count § 🧮 Wie oft da? § 🍬 Rote Bonbons zählen § l = [3, 1, 2]⏎print(l.count(3)) § Die Liste heißt hier l
sort § 🗄️ Regal umsortieren § 🏃 Nach Größe aufstellen § l = [3, 1, 2]⏎l.sort()⏎print(l) § Die Liste heißt hier l
reverse § 🔄 Reihe umdrehen § ⏪ Rückwärts § l = [3, 1, 2]⏎l.reverse()⏎print(l) § Die Liste heißt hier l
copy § 🖨️ Fotokopie § 👯 Zwilling § l = [3, 1, 2]⏎neu = l.copy()⏎print(neu) § Die Liste heißt hier l
"""

METHODEN_DICTIONARY = r"""
get § 🙋 Höflich fragen, ohne Absturz § 📖 Nachschlagen mit Ersatzantwort § d = {"name": "Mia"}⏎print(d.get("alter", "?")) § Schlüssel in Anführungszeichen
keys § 🔑 Alle Schlüssel § 📇 Alle Namen im Adressbuch § d = {"name": "Mia"}⏎print(d.keys()) § Schlüssel in Anführungszeichen
values § 📦 Alle Inhalte § 📞 Alle Nummern § d = {"name": "Mia"}⏎print(d.values()) § Schlüssel in Anführungszeichen
items § 👫 Alle Paare § 🧾 Name mit Preis § d = {"name": "Mia"}⏎print(d.items()) § Schlüssel in Anführungszeichen
update § 🔄 Eintrag auffrischen § 📱 Kontakte aktualisieren § d = {"name": "Mia"}⏎d.update({"alter": 5})⏎print(d) § Schlüssel in Anführungszeichen
pop § 🎈 Rausnehmen und behalten § 📤 Akte entnehmen § d = {"name": "Mia"}⏎print(d.pop("name"), d) § Schlüssel in Anführungszeichen
popitem § 🥞 Letztes Paar nehmen § 📚 Oberstes Buch § d = {"name": "Mia"}⏎print(d.popitem()) § Schlüssel in Anführungszeichen
setdefault § 🪑 Nur setzen, wenn frei § 🅿️ Parkplatz nehmen, falls leer § d = {"name": "Mia"}⏎d.setdefault("alter", 5)⏎print(d) § Schlüssel in Anführungszeichen
fromkeys § 📋 Leere Liste mit Namen vorbereiten § 🎟️ Allen dasselbe geben § d = {"name": "Mia"}⏎print(dict.fromkeys(["a", "b"], 0)) § Schlüssel in Anführungszeichen
clear § 🧹 Alles löschen § 📕 Leeres Buch § d = {"name": "Mia"}⏎d.clear()⏎print(d) § Schlüssel in Anführungszeichen
copy § 🖨️ Kopie machen § 👯 Zwilling § d = {"name": "Mia"}⏎neu = d.copy()⏎print(neu) § Schlüssel in Anführungszeichen
"""

METHODEN_SET = r"""
add § ➕ Murmel in den Beutel § 🃏 Neue Karte § a = {1, 2}⏎b = {2, 3}⏎a.add(5)⏎print(a) § Sets haben keine feste Reihenfolge
remove § ✂️ Rausnehmen (muss da sein) § 🚮 Wegwerfen § a = {1, 2}⏎b = {2, 3}⏎a.remove(1)⏎print(a) § Sets haben keine feste Reihenfolge
discard § 🤷 Rausnehmen, falls da § 🧹 Sanft entfernen § a = {1, 2}⏎b = {2, 3}⏎a.discard(9)⏎print(a) § Sets haben keine feste Reihenfolge
pop § 🎲 Irgendeine Murmel ziehen § 🎰 Los ziehen § a = {1, 2}⏎b = {2, 3}⏎print(a.pop()) § Sets haben keine feste Reihenfolge
clear § 🗑️ Beutel leeren § 🧹 Tabula rasa § a = {1, 2}⏎b = {2, 3}⏎a.clear()⏎print(a) § Sets haben keine feste Reihenfolge
copy § 🖨️ Kopie § 👯 Zwilling § a = {1, 2}⏎b = {2, 3}⏎print(a.copy()) § Sets haben keine feste Reihenfolge
union § 🤝 Alles zusammen § 🥣 Zwei Schüsseln mischen § a = {1, 2}⏎b = {2, 3}⏎print(a.union(b)) § Sets haben keine feste Reihenfolge
intersection § 🎯 Was beide haben § 👫 Gemeinsame Freunde § a = {1, 2}⏎b = {2, 3}⏎print(a.intersection(b)) § Sets haben keine feste Reihenfolge
difference § ➖ Was nur ich habe § 🃏 Karten, die dir fehlen § a = {1, 2}⏎b = {2, 3}⏎print(a.difference(b)) § Sets haben keine feste Reihenfolge
symmetric_difference § 🔀 Nur bei einem von beiden § 🧦 Einzelne Socken § a = {1, 2}⏎b = {2, 3}⏎print(a.symmetric_difference(b)) § Sets haben keine feste Reihenfolge
update § 📥 Alles dazuschütten § 🔄 Sammlung erweitern § a = {1, 2}⏎b = {2, 3}⏎a.update(b)⏎print(a) § Sets haben keine feste Reihenfolge
intersection_update § ✂️ Nur Gemeinsames behalten § 🧽 Rest wegwischen § a = {1, 2}⏎b = {2, 3}⏎a.intersection_update(b)⏎print(a) § Sets haben keine feste Reihenfolge
difference_update § 🚮 Deins bei mir streichen § ➖ Abhaken § a = {1, 2}⏎b = {2, 3}⏎a.difference_update(b)⏎print(a) § Sets haben keine feste Reihenfolge
symmetric_difference_update § 🔀 Nur Einzelstücke behalten § 🧦 Paare raus § a = {1, 2}⏎b = {2, 3}⏎a.symmetric_difference_update(b)⏎print(a) § Sets haben keine feste Reihenfolge
issubset § 🪆 Passt ganz hinein? § 📦 Kleine in großer Kiste? § a = {1, 2}⏎b = {2, 3}⏎print({1}.issubset(a)) § Sets haben keine feste Reihenfolge
issuperset § 🏠 Enthält alles davon? § 🎒 Hat alles von der Packliste? § a = {1, 2}⏎b = {2, 3}⏎print(a.issuperset({1})) § Sets haben keine feste Reihenfolge
isdisjoint § 🚧 Gar nichts gemeinsam? § 🏝️ Getrennte Inseln? § a = {1, 2}⏎b = {2, 3}⏎print(a.isdisjoint(b)) § Sets haben keine feste Reihenfolge
"""

MODULE = r"""
math.sqrt § 📐 Die Seitenlänge eines Quadrats finden. § 🧮 Die Wurzeltaste am Taschenrechner. § import math⏎print(math.sqrt(16)) § import math nicht vergessen
math.pi § 🍕 Die Zahl für alles Runde. § 🎡 Braucht man beim Riesenrad. § import math⏎print(math.pi) § Ohne ()
math.ceil § 🚌 41 Leute brauchen einen ganzen Bus mehr. § ⬆️ Immer aufrunden. § import math⏎print(math.ceil(2.1)) § Geht nach oben
math.floor § ⬇️ Immer abrunden. § 🎂 Du bist 20, bis du 21 wirst. § import math⏎print(math.floor(2.9)) § Geht nach unten
random.randint § 🎲 Würfeln. § 🎰 Losnummer ziehen. § import random⏎print(random.randint(1, 6)) § Beide Zahlen zählen mit
random.choice § 🎩 Zettel aus dem Hut. § 🍬 Blind ein Bonbon greifen. § import random⏎print(random.choice(["a", "b"])) § Liste darf nicht leer sein
random.shuffle § 🃏 Karten mischen. § 🔀 Playlist auf Zufall. § import random⏎l = [1, 2, 3]⏎random.shuffle(l)⏎print(l) § Ändert die Liste selbst
random.sample § 🎟️ Mehrere Gewinner ohne Doppelte. § ⚽ Mannschaft auswählen. § import random⏎print(random.sample(range(1, 50), 6)) § Nicht mehr ziehen als da ist
datetime.date.today § 📅 Auf den Kalender schauen. § 🗞️ Datum auf der Zeitung. § import datetime⏎print(datetime.date.today()) § Jahr-Monat-Tag
datetime.datetime.now § ⌚ Auf die Uhr schauen. § 📸 Zeitstempel auf dem Foto. § import datetime⏎print(datetime.datetime.now()) § Mit Uhrzeit
time.sleep § 😴 Kurzes Nickerchen. § 🚦 Warten an der Ampel. § import time⏎time.sleep(2)⏎print("Wach") § Zahl sind Sekunden
os.getcwd § 🗺️ 'Sie sind hier'. § 📂 In welchem Ordner stehe ich? § import os⏎print(os.getcwd()) § Mit ()
os.listdir § 👀 In die Schublade schauen. § 📋 Inhaltsverzeichnis. § import os⏎print(os.listdir(".")) § . heißt: dieser Ordner
os.mkdir § 📁 Neue Mappe anlegen. § 📦 Neuen Karton aufstellen. § import os⏎os.mkdir("neu") § Fehler, wenn es ihn schon gibt
json.dumps § 🧳 Koffer packen zum Verschicken. § 📨 In einen Umschlag stecken. § import json⏎print(json.dumps({"a": 1})) § Macht Text daraus
json.loads § 📬 Umschlag öffnen. § 🧳 Koffer auspacken. § import json⏎print(json.loads('{"a": 1}')) § Braucht gültiges JSON
"""

DATEIEN = r"""
open zum Schreiben § 📝 Neues leeres Blatt nehmen. § 🧽 Tafel wischen und neu schreiben. § with open("a.txt", "w") as d:⏎    d.write("Hallo") § "w" löscht den alten Inhalt
open zum Anhängen § ➕ Unten weiterschreiben. § 📔 Neuer Tagebucheintrag. § with open("a.txt", "a") as d:⏎    d.write("Neu") § "a" behält alles
read § 📖 Das ganze Buch lesen. § 🥤 Glas in einem Zug. § with open("a.txt", "w") as d:⏎    d.write("Hi")⏎with open("a.txt") as d:⏎    print(d.read()) § Datei muss existieren
readline § ☝️ Nur eine Zeile lesen. § 🎫 Ein Ticket abreißen. § with open("a.txt", "w") as d:⏎    d.write("1\n2")⏎with open("a.txt") as d:⏎    print(d.readline()) § Nächster Aufruf: nächste Zeile
readlines § 📋 Alle Zeilen als Liste. § 🍞 Brot komplett in Scheiben. § with open("a.txt", "w") as d:⏎    d.write("1\n2")⏎with open("a.txt") as d:⏎    print(d.readlines()) § Am Ende steht \n
write § ✍️ Aufschreiben. § 🖊️ Unterschreiben. § with open("a.txt", "w") as d:⏎    d.write("Text\n") § Zeilenumbruch selbst setzen
writelines § 🗒️ Mehrere Zettel auf einmal einkleben. § 📚 Stapel ablegen. § with open("a.txt", "w") as d:⏎    d.writelines(["a\n", "b\n"]) § Setzt keine Umbrüche
"""

FEHLER = r"""
SyntaxError § ✏️ Rechtschreibfehler im Satz. § 🧩 Ein Puzzleteil passt nicht. § print("Hallo") § Passiert bei fehlender Klammer oder Anführungszeichen
IndentationError § 📏 Schief eingerückt. § 🪜 Eine Stufe fehlt. § if True:⏎    print("ok") § 4 Leerzeichen nach dem :
NameError § 📛 Jemanden rufen, den es nicht gibt. § 📭 Brief an falschen Namen. § try:⏎    print(xyz)⏎except NameError:⏎    print("Unbekannt") § Tippfehler prüfen
TypeError § 🍎 Äpfel plus Autos. § 🔌 Falscher Stecker. § try:⏎    "a" + 1⏎except TypeError:⏎    print("Passt nicht") § Zahl mit str() umwandeln
ValueError § 🔤 'abc' als Hausnummer. § 👟 Schuhgröße 'blau'. § try:⏎    int("abc")⏎except ValueError:⏎    print("Keine Zahl") § Eingaben prüfen
IndexError § 🚪 Zimmer 10 im Haus mit 3 Zimmern. § 💺 Sitz, den es nicht gibt. § try:⏎    [1, 2][5]⏎except IndexError:⏎    print("Zu weit") § Zählen beginnt bei 0
KeyError § 📇 Name steht nicht im Adressbuch. § 🔑 Falscher Schlüssel. § try:⏎    {"a": 1}["b"]⏎except KeyError:⏎    print("Fehlt") § .get() benutzen
AttributeError § 🚲 Beim Fahrrad den Scheibenwischer suchen. § 📺 Knopf, den es nicht gibt. § try:⏎    (5).upper()⏎except AttributeError:⏎    print("Kann das nicht") § dir() zeigt, was geht
ZeroDivisionError § 🍕 Pizza auf 0 Leute verteilen. § ➗ Teilen durch nichts. § try:⏎    1 / 0⏎except ZeroDivisionError:⏎    print("Geht nicht") § Vorher auf 0 prüfen
FileNotFoundError § 🗄️ Akte ist nicht im Schrank. § 🏚️ Adresse ohne Haus. § try:⏎    open("gibtsnicht.txt")⏎except FileNotFoundError:⏎    print("Nicht da") § Name und Ordner prüfen
ModuleNotFoundError § 🧰 Werkzeugkasten nicht gekauft. § 📚 Buch fehlt im Regal. § try:⏎    import gibtsnicht⏎except ModuleNotFoundError:⏎    print("Fehlt") § pip install im Terminal
KeyboardInterrupt § ✋ Du sagst selbst Stopp. § 🛑 Notaus-Knopf. § print("Stoppen mit control + C") § Ist kein echter Fehler
"""

KATEGORIEN = {
    "Grundwörter (if, for, def ...)": GRUNDWOERTER,
    "Eingebaute Funktionen": FUNKTIONEN,
    "Text-Befehle": METHODEN_TEXT,
    "Listen-Befehle": METHODEN_LISTE,
    "Dictionary-Befehle": METHODEN_DICTIONARY,
    "Set-Befehle": METHODEN_SET,
    "Module (math, random ...)": MODULE,
    "Dateien lesen und schreiben": DATEIEN,
    "Fehlerarten": FEHLER,
}


def befehle(kategorie):
    liste = []
    for zeile in KATEGORIEN[kategorie].strip().split("\n"):
        name, v1, v2, code, achten = zeile.split(" § ")
        liste.append((name, v1, v2, code.replace("⏎", "\n"), achten))
    return liste
