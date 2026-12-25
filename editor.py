# Übungs-Editor wie in PyCharm. Der Code läuft im Browser des Besuchers (Pyodide), nicht auf dem Server.
import streamlit as st

PYODIDE = "https://cdn.jsdelivr.net/npm/pyodide@314.0.8/"

HTML = r"""
<style>
 body{margin:0;font-family:sans-serif;background:#1e1f22;color:#dfe1e5;border-radius:14px;overflow:hidden}
 .bar{display:flex;gap:8px;align-items:center;padding:8px 12px;background:#2b2d30}
 .tab{border-bottom:3px solid #8b5cf6;padding:4px 8px}
 select,button{border:0;border-radius:8px;padding:7px 12px;background:#43454a;color:#fff;cursor:pointer}
 #run{background:#3d9a50;margin-left:auto} button:disabled{opacity:.5}
 .code{display:flex;height:270px}
 #nr{margin:0;padding:10px 8px;text-align:right;color:#6f737a;font:15px/22px monospace;overflow:hidden;min-width:26px}
 textarea{flex:1;border:0;outline:0;resize:none;background:#1e1f22;color:#dfe1e5;font:15px/22px monospace;padding:10px;white-space:pre}
 #ein{display:block;height:44px;flex:none;width:100%;box-sizing:border-box;background:#25262a;border-top:1px solid #43454a}
 #aus{margin:0;height:150px;overflow:auto;padding:10px 12px;background:#2b2d30;border-top:2px solid #43454a;font:14px/20px monospace;white-space:pre-wrap}
</style>
<div class="bar">
 <span class="tab">🐍 main.py</span>
 <select id="aufgabe"></select>
 <button id="run">▶ Run</button><button id="stop" disabled>■ Stop</button>
</div>
<div class="code"><pre id="nr">1</pre><textarea id="code" spellcheck="false" autocapitalize="off"></textarea></div>
<textarea id="ein" placeholder="Eingaben für input(): eine pro Zeile, VOR dem Run eintippen"></textarea>
<pre id="aus">Konsole: Tipp deinen Code und drück ▶ Run. 😺</pre>
<script>
const AUFGABEN = [
 ["Freies Üben", "# Hier selber tippen\n", ""],
 ["1: print", "# Zeig deinen Spitznamen an\n", ""],
 ["2: Variablen", "# Speichere 10 in punkte und zeig punkte an\n", ""],
 ["3: input", "# Frag nach dem Namen und sag Hallo\n", "Mia"],
 ["4: if", "alter = 20\n# Wenn alter mindestens 18 ist: zeig 'erwachsen'\n", ""],
 ["5: for", "# Zeig die Zahlen 0 bis 4 an\n", ""],
 ["6: Funktion", "# Schreib eine Funktion plus(a, b) und ruf sie auf\n", ""],
];
const $ = id => document.getElementById(id);
const code = $("code"), aus = $("aus"), run = $("run"), stop = $("stop");
AUFGABEN.forEach((a, i) => $("aufgabe").add(new Option(a[0], i)));
function nummern(){ $("nr").textContent = code.value.split("\n").map((_, i) => i + 1).join("\n"); $("nr").scrollTop = code.scrollTop; }
function laden(){ const a = AUFGABEN[$("aufgabe").value]; code.value = a[1]; $("ein").value = a[2]; nummern(); }
$("aufgabe").onchange = laden; code.oninput = nummern; code.onscroll = nummern;
code.onkeydown = e => {
  if (e.key !== "Tab" && e.key !== "Enter") return;
  e.preventDefault();
  let t = "    ";
  if (e.key === "Enter") {
    const zeile = code.value.slice(0, code.selectionStart).split("\n").pop();
    t = "\n" + zeile.match(/^ */)[0] + (zeile.trimEnd().endsWith(":") ? "    " : "");
  }
  code.setRangeText(t, code.selectionStart, code.selectionEnd, "end"); nummern();
};
const ARBEITER = `
import {loadPyodide} from "__PYODIDE__pyodide.mjs";
let py;
const bereit = loadPyodide({indexURL: "__PYODIDE__"}).then(p => py = p);
onmessage = async e => {
  try {
    await bereit;
    const zeilen = e.data.eingaben.split("\\n");
    let i = 0;
    py.setStdin({stdin: () => i < zeilen.length ? zeilen[i++] : undefined});
    py.setStdout({batched: t => postMessage({text: t})});
    py.setStderr({batched: t => postMessage({text: t})});
    postMessage({start: true});
    const g = py.toPy({__name__: "__main__"});
    await py.runPythonAsync(e.data.code, {globals: g});
  } catch (f) { postMessage({text: String(f.message || f).split('File "<exec>", ').pop()}); }
  postMessage({fertig: true});
};`;
let w, zahl;
function neu(){
  w = new Worker(URL.createObjectURL(new Blob([ARBEITER], {type: "text/javascript"})), {type: "module"});
  w.onmessage = e => {
    if (e.data.start) aus.textContent = "";
    else if (e.data.fertig) { if (!aus.textContent) aus.textContent = "(Fertig, aber nichts angezeigt. Benutz print.)"; frei(); }
    else if (++zahl <= 500) { aus.textContent += e.data.text + "\n"; aus.scrollTop = aus.scrollHeight; }
  };
  w.onerror = () => { aus.textContent = "Python konnte nicht laden. Ist das Internet an?"; w = null; frei(); };
}
function frei(){ run.disabled = false; stop.disabled = true; }
run.onclick = () => {
  if (!w) neu();
  zahl = 0; run.disabled = true; stop.disabled = false;
  aus.textContent = "Python startet ... (beim ersten Mal etwas länger)";
  w.postMessage({code: code.value, eingaben: $("ein").value});
};
stop.onclick = () => { w.terminate(); w = null; aus.textContent += "\n■ Gestoppt."; frei(); };
laden();
</script>
"""


def editor_seite():
    st.header("💻 Üben wie in PyCharm")
    st.write("Wende an, was du in den Leveln gelernt hast. Such dir oben eine Aufgabe aus.")
    st.iframe(HTML.replace("__PYODIDE__", PYODIDE), height=540)
    with st.expander("📱 Diese Seite wie eine App aufs Handy holen"):
        st.write("Das geht, sobald die Seite öffentlich ist:")
        st.write("- **iPhone:** in Safari öffnen → Teilen-Knopf → **Zum Home-Bildschirm**")
        st.write("- **Android:** in Chrome öffnen → Menü **⋮** → **Zum Startbildschirm hinzufügen**")
    with st.expander("🛠️ So entsteht eine eigene App"):
        st.write("1. **Idee:** Was soll die App können? (Wie ein Einkaufszettel vor dem Laden)")
        st.write("2. **Code in PyCharm schreiben:** z. B. `app.py` mit `import streamlit as st`")
        st.code('import streamlit as st\n\nst.title("Meine App")\nif st.button("Miau"):\n    st.write("🐱")')
        st.write("3. **Testen:** im Terminal `streamlit run app.py`")
        st.write("4. **Veröffentlichen:** Code auf GitHub laden und mit Streamlit Community Cloud starten")
