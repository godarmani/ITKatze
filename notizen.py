# Mein Plan: Notizen und Code Stufe für Stufe. Gespeichert wird im Browser des Besuchers, nicht auf dem Server.
import hashlib

import streamlit as st

HTML = r"""
<style>
 body{margin:0;font-family:sans-serif;color:#31333f}
 .kopf{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px;align-items:center}
 button,.knopf{border:0;border-radius:10px;padding:8px 12px;background:#ede9fe;color:#4c1d95;cursor:pointer;font-size:14px}
 #neu{background:#8b5cf6;color:#fff}
 .stufe{background:#fff;border:2px solid #ddd6fe;border-radius:16px;padding:12px;margin-bottom:12px}
 .fertig{border-color:#86efac;background:#f0fdf4}
 .zeile{display:flex;gap:6px;align-items:center}
 input[type=text]{flex:1;font-size:16px;font-weight:bold;border:0;border-bottom:2px solid #ddd6fe;background:transparent;padding:4px;min-width:0}
 textarea{width:100%;box-sizing:border-box;margin-top:8px;border-radius:10px;border:1px solid #ddd6fe;padding:8px;font-size:14px;resize:vertical}
 .code{font-family:monospace;background:#1e1f22;color:#dfe1e5;border:0}
 #status{font-size:13px;color:#6b7280}
</style>
<div class="kopf">
 <button id="neu">➕ Neue Stufe</button>
 <button id="raus">⬇️ Sicherung herunterladen</button>
 <label class="knopf">⬆️ Sicherung laden<input id="rein" type="file" accept=".json" hidden></label>
 <span id="status"></span>
</div>
<div id="liste"></div>
<script>
const SCHLUESSEL = "lernplan-__KONTO__";
const liste = document.getElementById("liste"), status = document.getElementById("status");
const sauber = s => ({titel: String(s.titel || ""), notiz: String(s.notiz || ""), code: String(s.code || ""), fertig: !!s.fertig});
let stufen = [];
try { stufen = JSON.parse(localStorage.getItem(SCHLUESSEL) || "[]").map(sauber); } catch (e) {}
if (!stufen.length) stufen = [sauber({titel: "Stufe 1: Mein Ziel"})];
function speichern(){
  try { localStorage.setItem(SCHLUESSEL, JSON.stringify(stufen)); status.textContent = "💾 gespeichert"; }
  catch (e) { status.textContent = "⚠️ Speichern geht hier nicht. Lade eine Sicherung herunter!"; }
}
function el(art, eigenschaften){ return Object.assign(document.createElement(art), eigenschaften || {}); }
function zeigen(){
  liste.textContent = "";
  stufen.forEach((s, i) => {
    const box = el("div", {className: "stufe" + (s.fertig ? " fertig" : "")});
    const oben = el("div", {className: "zeile"});
    const haken = el("input", {type: "checkbox", checked: s.fertig, title: "Geschafft"});
    haken.onchange = () => { s.fertig = haken.checked; speichern(); zeigen(); };
    const titel = el("input", {type: "text", value: s.titel, placeholder: "Stufe " + (i + 1) + ": Was willst du schaffen?"});
    titel.oninput = () => { s.titel = titel.value; speichern(); };
    const hoch = el("button", {textContent: "↑", disabled: i === 0});
    hoch.onclick = () => { [stufen[i - 1], stufen[i]] = [stufen[i], stufen[i - 1]]; speichern(); zeigen(); };
    const weg = el("button", {textContent: "🗑️"});
    weg.onclick = () => {
      if (weg.textContent !== "Sicher?") { weg.textContent = "Sicher?"; setTimeout(() => weg.textContent = "🗑️", 3000); return; }
      stufen.splice(i, 1); speichern(); zeigen();
    };
    oben.append(haken, titel, hoch, weg);
    const notiz = el("textarea", {rows: 3, value: s.notiz, placeholder: "📝 Notizen ..."});
    notiz.oninput = () => { s.notiz = notiz.value; speichern(); };
    const code = el("textarea", {rows: 5, value: s.code, placeholder: "# 💻 Dein Code ...", className: "code", spellcheck: false});
    code.oninput = () => { s.code = code.value; speichern(); };
    box.append(oben, notiz, code);
    liste.append(box);
  });
}
document.getElementById("neu").onclick = () => { stufen.push(sauber({})); speichern(); zeigen(); liste.lastChild.scrollIntoView(); };
document.getElementById("raus").onclick = () => {
  const a = el("a", {href: URL.createObjectURL(new Blob([JSON.stringify(stufen, null, 2)], {type: "application/json"})), download: "mein-lernplan.json"});
  document.body.append(a); a.click(); a.remove();
};
document.getElementById("rein").onchange = async e => {
  try {
    const neu = JSON.parse(await e.target.files[0].text()).map(sauber);
    stufen = stufen.concat(neu); speichern(); zeigen(); status.textContent = "✅ Sicherung dazugeladen";
  } catch (f) { status.textContent = "⚠️ Das ist keine Sicherung von dieser Seite."; }
  e.target.value = "";
};
zeigen();
</script>
"""


def notizen_seite(wer):
    st.header("📒 Mein Plan")
    st.write("Plane Stufe für Stufe, schreib Notizen und sichere deinen Code. Haken setzen = geschafft. ✅")
    konto = hashlib.sha256(wer.lower().encode()).hexdigest()[:16]
    st.iframe(HTML.replace("__KONTO__", konto), height=720)
    st.info("💾 Gespeichert wird **nur in diesem Browser auf diesem Gerät**. Für ein anderes Gerät oder zur "
            "Sicherheit: **Sicherung herunterladen**. Keine Passwörter hier speichern.")


NOTIZ = r"""
<style>body{margin:0;font-family:sans-serif}textarea{width:100%;height:270px;box-sizing:border-box;border:2px solid #fbcfe8;border-radius:12px;
background:#fffbeb;padding:10px;font-size:14px;resize:none}small{color:#6b7280}</style>
<textarea id="t" placeholder="📝 Deine Notizen, Ideen, To-dos ..."></textarea><small id="s">Bleibt nur in diesem Browser. Keine Passwörter!</small>
<script>
const k = "schnellnotiz-__KONTO__", t = document.getElementById("t"), s = document.getElementById("s");
try { t.value = localStorage.getItem(k) || ""; } catch (e) {}
t.oninput = () => { try { localStorage.setItem(k, t.value); s.textContent = "💾 gespeichert"; } catch (e) { s.textContent = "⚠️ Speichern geht hier nicht."; } };
</script>
"""


def schnellnotiz(wer):
    konto = hashlib.sha256(wer.lower().encode()).hexdigest()[:16]
    st.iframe(NOTIZ.replace("__KONTO__", konto), height=305)
