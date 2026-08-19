#!/usr/bin/env python3
"""Build a single self-contained offline HTML reader from the archive.

Reads every markdown file in the repo root plus AGI_FRAMEWORK/ and emits
offline/wisdom-archive.html — one file, no network dependencies except the
Google Fonts stylesheet, which degrades to the declared fallback stack.

Usage:  python3 offline/build_reader.py
"""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "offline" / "wisdom-archive.html"

# Thematic grouping, taken from the index in "00 - PLAYLIST_WISDOM_INDEX.md".
THEMES = {
    "quantum": [1, 3, 4, 5, 16, 23, 25, 34, 44, 46, 51, 54, 55],
    "systems": [11, 13, 14, 17, 19, 20, 21, 22, 26, 28, 29, 30, 31],
    "mind": [6, 7, 8, 9, 10, 24, 49, 52, 53],
    "esoteric": [2, 15, 18, 36, 37, 38, 39, 40, 41, 42, 43, 45, 47],
    "lore": [12, 27, 32, 33, 35, 48, 50],
}

THEME_LABEL = {
    "quantum": "Quantum & Consciousness",
    "systems": "AI, Maths & Systems",
    "mind": "Cognition & Psychology",
    "esoteric": "Esoteric & Universal Law",
    "lore": "Lore & Craft",
    "framework": "Derived Framework",
    "index": "Index",
}


def theme_for(num):
    for key, nums in THEMES.items():
        if num in nums:
            return key
    return "lore"


def collect():
    docs = []

    for path in sorted(ROOT.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        stem = path.stem
        match = re.match(r"^(\d+)\s*-\s*(.*)$", stem)
        if not match:
            continue
        num = int(match.group(1))
        title = match.group(2).strip()
        docs.append(
            {
                "id": f"doc-{num:02d}",
                "num": f"{num:02d}",
                "title": title,
                "theme": "index" if num == 0 else theme_for(num),
                "body": text,
            }
        )

    fw_dir = ROOT / "AGI_FRAMEWORK"
    if fw_dir.is_dir():
        for path in sorted(fw_dir.glob("*.md")):
            match = re.match(r"^(\d+)\s*-\s*(.*)$", path.stem)
            if not match:
                continue
            num = int(match.group(1))
            docs.append(
                {
                    "id": f"fw-{num:02d}",
                    "num": f"F{num}",
                    "title": match.group(2).strip().title(),
                    "theme": "framework",
                    "body": path.read_text(encoding="utf-8"),
                }
            )

    # Group by theme so the index reads as contiguous sections; the playlist
    # number stays visible on every row, so original order is not lost.
    order = ["framework", "index", "quantum", "systems", "mind", "esoteric", "lore"]
    docs.sort(key=lambda d: (order.index(d["theme"]), d["id"]))
    return docs


HTML = r"""<title>Wisdom Archive Reader</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Spectral:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap">

<style>
:root{
  --ground:#EDEFF1;
  --surface:#F7F8F9;
  --surface-2:#E2E6E9;
  --ink:#131A20;
  --ink-soft:#455059;
  --ink-faint:#7C8892;
  --rule:#CFD5DA;
  --brass:#9A6B22;
  --brass-soft:#C08A3E;
  --sel:#E6DCC7;

  --t-quantum:#4E5DB0;
  --t-systems:#1F7A7A;
  --t-mind:#A76A1E;
  --t-esoteric:#8A4E86;
  --t-lore:#9C5433;
  --t-framework:#9A6B22;
  --t-index:#5C6670;

  --display:"Fraunces","Iowan Old Style",Georgia,serif;
  --body:"Spectral","Iowan Old Style",Georgia,serif;
  --mono:"IBM Plex Mono",ui-monospace,"SF Mono",Menlo,monospace;

  --rail:19rem;
  --scale:1;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --ground:#0E1418;
    --surface:#141B21;
    --surface-2:#1D262D;
    --ink:#DFE5EA;
    --ink-soft:#A3AEB7;
    --ink-faint:#6F7C86;
    --rule:#2A353D;
    --brass:#D2A05A;
    --brass-soft:#A87A3B;
    --sel:#3A3020;
    --t-quantum:#8A97E0;
    --t-systems:#3FA8A5;
    --t-mind:#D19A47;
    --t-esoteric:#B683B2;
    --t-lore:#C58058;
    --t-framework:#D2A05A;
    --t-index:#8894A0;
  }
}
:root[data-theme="dark"]{
  --ground:#0E1418;
  --surface:#141B21;
  --surface-2:#1D262D;
  --ink:#DFE5EA;
  --ink-soft:#A3AEB7;
  --ink-faint:#6F7C86;
  --rule:#2A353D;
  --brass:#D2A05A;
  --brass-soft:#A87A3B;
  --sel:#3A3020;
  --t-quantum:#8A97E0;
  --t-systems:#3FA8A5;
  --t-mind:#D19A47;
  --t-esoteric:#B683B2;
  --t-lore:#C58058;
  --t-framework:#D2A05A;
  --t-index:#8894A0;
}

*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;
  background:var(--ground);
  color:var(--ink);
  font-family:var(--body);
  font-size:calc(1rem * var(--scale));
  line-height:1.65;
  font-synthesis-weight:none;
}
::selection{background:var(--sel)}

/* ---------- shell ---------- */
.shell{display:flex;min-height:100vh}

/* ---------- index rail ---------- */
.rail{
  width:var(--rail);flex:0 0 var(--rail);
  background:var(--surface);
  border-right:1px solid var(--rule);
  display:flex;flex-direction:column;
  position:sticky;top:0;height:100vh;
}
.rail-head{padding:1.4rem 1.25rem 0.9rem;border-bottom:1px solid var(--rule)}
.wordmark{
  font-family:var(--display);font-weight:700;font-size:1.24rem;
  letter-spacing:-0.01em;margin:0 0 0.15rem;line-height:1.2;
}
.wordmark span{color:var(--brass)}
.tagline{
  font-family:var(--mono);font-size:0.64rem;text-transform:uppercase;
  letter-spacing:0.14em;color:var(--ink-faint);margin:0;
}
.search-wrap{padding:0.85rem 1.25rem;border-bottom:1px solid var(--rule)}
input[type=search]{
  width:100%;padding:0.55rem 0.7rem;
  font-family:var(--mono);font-size:0.78rem;
  background:var(--ground);color:var(--ink);
  border:1px solid var(--rule);border-radius:2px;
  -webkit-appearance:none;appearance:none;
}
input[type=search]:focus{outline:2px solid var(--brass);outline-offset:1px;border-color:transparent}
.chips{display:flex;flex-wrap:wrap;gap:0.3rem;padding:0.7rem 1.25rem;border-bottom:1px solid var(--rule)}
.chip{
  font-family:var(--mono);font-size:0.6rem;text-transform:uppercase;
  letter-spacing:0.09em;padding:0.24rem 0.5rem;
  background:transparent;color:var(--ink-faint);
  border:1px solid var(--rule);border-radius:2px;cursor:pointer;
}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--ground);border-color:var(--ink)}
.chip:focus-visible{outline:2px solid var(--brass);outline-offset:1px}

.toc{overflow-y:auto;flex:1;padding:0.5rem 0 3rem;-webkit-overflow-scrolling:touch}
.toc-group{
  font-family:var(--mono);font-size:0.6rem;text-transform:uppercase;
  letter-spacing:0.13em;color:var(--ink-faint);
  padding:1.1rem 1.25rem 0.4rem;
}
.toc a{
  display:grid;grid-template-columns:2.4rem 1fr;gap:0.15rem;
  padding:0.5rem 1.25rem 0.5rem 0.95rem;
  border-left:3px solid transparent;
  color:var(--ink-soft);text-decoration:none;font-size:0.86rem;line-height:1.35;
}
.toc a .n{font-family:var(--mono);font-size:0.68rem;color:var(--ink-faint);padding-top:0.15rem}
.toc a:hover{background:var(--surface-2);color:var(--ink)}
.toc a[aria-current="true"]{background:var(--surface-2);color:var(--ink);font-weight:600}
.toc a:focus-visible{outline:2px solid var(--brass);outline-offset:-2px}
.toc a[data-theme=quantum]{border-left-color:var(--t-quantum)}
.toc a[data-theme=systems]{border-left-color:var(--t-systems)}
.toc a[data-theme=mind]{border-left-color:var(--t-mind)}
.toc a[data-theme=esoteric]{border-left-color:var(--t-esoteric)}
.toc a[data-theme=lore]{border-left-color:var(--t-lore)}
.toc a[data-theme=framework]{border-left-color:var(--t-framework)}
.toc a[data-theme=index]{border-left-color:var(--t-index)}
.no-hits{padding:1.5rem 1.25rem;color:var(--ink-faint);font-size:0.82rem}

/* ---------- reading pane ---------- */
.pane{flex:1;min-width:0;display:flex;flex-direction:column}
.topbar{
  position:sticky;top:0;z-index:20;
  display:flex;align-items:center;gap:0.7rem;
  padding:0.55rem 1.5rem;
  background:color-mix(in srgb,var(--ground) 88%,transparent);
  backdrop-filter:blur(10px);
  border-bottom:1px solid var(--rule);
}
.crumb{
  font-family:var(--mono);font-size:0.66rem;text-transform:uppercase;
  letter-spacing:0.11em;color:var(--ink-faint);
  flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
}
.tool{
  font-family:var(--mono);font-size:0.7rem;
  background:transparent;color:var(--ink-soft);
  border:1px solid var(--rule);border-radius:2px;
  padding:0.3rem 0.5rem;cursor:pointer;line-height:1;
}
.tool:hover{color:var(--ink);border-color:var(--ink-faint)}
.tool:focus-visible{outline:2px solid var(--brass);outline-offset:1px}
.menu-btn{display:none}

article{
  width:100%;max-width:44rem;margin:0 auto;
  padding:3rem 1.5rem 5rem;
}

/* ---------- prose ---------- */
article h1{
  font-family:var(--display);font-weight:700;font-size:2.05rem;
  line-height:1.15;letter-spacing:-0.018em;text-wrap:balance;
  margin:0 0 1.6rem;
}
article h2{
  font-family:var(--display);font-weight:600;font-size:1.32rem;
  line-height:1.25;text-wrap:balance;
  margin:2.8rem 0 0.9rem;padding-top:1.3rem;border-top:1px solid var(--rule);
}
article h3{
  font-family:var(--mono);font-weight:600;font-size:0.76rem;
  text-transform:uppercase;letter-spacing:0.11em;color:var(--brass);
  margin:2rem 0 0.7rem;
}
article h4{font-family:var(--display);font-weight:600;font-size:1.02rem;margin:1.6rem 0 0.5rem}
article hr + h2{border-top:0;padding-top:0;margin-top:0}
article h1 + h2{border-top:0;padding-top:0}
article p{margin:0 0 1.1rem}
article > p:first-of-type{font-size:1.03em}
article ul,article ol{margin:0 0 1.2rem;padding-left:1.15rem}
article li{margin-bottom:0.6rem}
article li::marker{color:var(--brass-soft)}
article strong{font-weight:600;color:var(--ink)}
article em{font-style:italic}
article a{color:var(--brass);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
article a:hover{text-decoration-thickness:2px}
article hr{border:0;border-top:1px solid var(--rule);margin:2.4rem 0}
article blockquote{
  margin:1.4rem 0;padding:0.9rem 1.15rem;
  background:var(--surface);border-left:3px solid var(--brass-soft);
  font-size:1.02em;
}
article blockquote p:last-child{margin-bottom:0}
article code{
  font-family:var(--mono);font-size:0.86em;
  background:var(--surface-2);padding:0.08em 0.24em;border-radius:2px;
}
article pre{
  font-family:var(--mono);font-size:0.78rem;line-height:1.55;
  background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--brass-soft);
  padding:0.95rem 1.1rem;overflow-x:auto;margin:0 0 1.3rem;
  -webkit-overflow-scrolling:touch;
}
article pre code{background:none;padding:0;font-size:inherit}
.table-scroll{overflow-x:auto;margin:0 0 1.4rem;-webkit-overflow-scrolling:touch}
article table{border-collapse:collapse;width:100%;font-size:0.86rem;font-variant-numeric:tabular-nums}
article th,article td{padding:0.5rem 0.7rem;text-align:left;border-bottom:1px solid var(--rule);vertical-align:top}
article th{
  font-family:var(--mono);font-size:0.66rem;text-transform:uppercase;
  letter-spacing:0.09em;color:var(--ink-faint);font-weight:500;
  border-bottom:1px solid var(--ink-faint);
}

.pager{
  display:flex;gap:0.75rem;max-width:44rem;margin:0 auto;
  padding:0 1.5rem 4rem;
}
.pager a{
  flex:1;padding:0.85rem 1rem;text-decoration:none;
  background:var(--surface);border:1px solid var(--rule);
  color:var(--ink-soft);
}
.pager a:hover{border-color:var(--brass-soft);color:var(--ink)}
.pager .lbl{
  display:block;font-family:var(--mono);font-size:0.6rem;
  text-transform:uppercase;letter-spacing:0.11em;color:var(--ink-faint);margin-bottom:0.2rem;
}
.pager .ttl{font-size:0.86rem;line-height:1.3}
.pager .next{text-align:right}
.scrim{display:none}

/* ---------- phone ---------- */
@media (max-width:860px){
  .rail{
    position:fixed;z-index:40;left:0;top:0;height:100dvh;
    width:min(86vw,21rem);flex-basis:auto;
    transform:translateX(-101%);transition:transform .22s ease;
    box-shadow:0 0 40px rgba(0,0,0,.28);
  }
  body.nav-open .rail{transform:none}
  body.nav-open .scrim{
    display:block;position:fixed;inset:0;z-index:30;
    background:rgba(6,10,13,.5);
  }
  .menu-btn{display:block}
  .topbar{padding:0.5rem 0.9rem;padding-top:max(0.5rem,env(safe-area-inset-top))}
  article{padding:2rem 1.15rem 4rem}
  article h1{font-size:1.62rem}
  article h2{font-size:1.18rem}
  .pager{padding:0 1.15rem 3.5rem;flex-direction:column}
}
@media (prefers-reduced-motion:reduce){
  .rail{transition:none}
}
</style>

<div class="shell">
  <nav class="rail" id="rail" aria-label="Archive index">
    <div class="rail-head">
      <p class="wordmark">Wisdom <span>Archive</span></p>
      <p class="tagline">55 syntheses &middot; 4 derived</p>
    </div>
    <div class="search-wrap">
      <input type="search" id="q" placeholder="Search all text&hellip;" aria-label="Search the archive">
    </div>
    <div class="chips" id="chips"></div>
    <div class="toc" id="toc"></div>
  </nav>
  <div class="scrim" id="scrim"></div>

  <main class="pane">
    <div class="topbar">
      <button class="tool menu-btn" id="menu" aria-label="Open index">&#9776;</button>
      <span class="crumb" id="crumb"></span>
      <button class="tool" id="smaller" aria-label="Decrease text size">A&minus;</button>
      <button class="tool" id="bigger" aria-label="Increase text size">A+</button>
      <button class="tool" id="theme" aria-label="Toggle colour theme">&#9681;</button>
    </div>
    <article id="doc"></article>
    <nav class="pager" id="pager" aria-label="Document navigation"></nav>
  </main>
</div>

<script id="corpus" type="application/json">__DOCS__</script>
<script>
(function(){
  "use strict";
  var DOCS = JSON.parse(document.getElementById("corpus").textContent);
  var LABELS = __LABELS__;
  var ORDER = ["framework","index","quantum","systems","mind","esoteric","lore"];

  /* ---------- markdown ---------- */
  function esc(s){
    return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  }
  function inline(s){
    var code = [];
    s = s.replace(/`([^`]+)`/g, function(_, c){
      code.push(c); return "\u0000" + (code.length - 1) + "\u0000";
    });
    s = esc(s);
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)[^)]*\)/g,
      '<a href="$2" target="_blank" rel="noopener">$1</a>');
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/(^|[^*\w])\*([^*\n]+)\*(?![*\w])/g, "$1<em>$2</em>");
    s = s.replace(/\u0000(\d+)\u0000/g, function(_, i){
      return "<code>" + esc(code[+i]) + "</code>";
    });
    return s;
  }
  function row(line){
    var cells = line.trim().replace(/^\|/,"").replace(/\|$/,"").split("|");
    return cells.map(function(c){ return c.trim(); });
  }
  function render(md){
    var lines = md.replace(/\r/g,"").split("\n");
    var out = [], i = 0;
    function flushList(tag, items){
      out.push("<" + tag + ">" + items.map(function(x){
        return "<li>" + inline(x) + "</li>";
      }).join("") + "</" + tag + ">");
    }
    while(i < lines.length){
      var line = lines[i];

      if(/^```/.test(line)){
        var buf = [];
        i++;
        while(i < lines.length && !/^```/.test(lines[i])){ buf.push(lines[i]); i++; }
        i++;
        out.push("<pre><code>" + esc(buf.join("\n")) + "</code></pre>");
        continue;
      }
      if(/^\s*$/.test(line)){ i++; continue; }
      if(/^(---|___|\*\*\*)\s*$/.test(line)){ out.push("<hr>"); i++; continue; }

      var h = /^(#{1,6})\s+(.*)$/.exec(line);
      if(h){
        var lvl = Math.min(h[1].length, 4);
        out.push("<h" + lvl + ">" + inline(h[2]) + "</h" + lvl + ">");
        i++; continue;
      }
      if(/^>\s?/.test(line)){
        var q = [];
        while(i < lines.length && /^>\s?/.test(lines[i])){
          q.push(lines[i].replace(/^>\s?/,"")); i++;
        }
        out.push("<blockquote><p>" + inline(q.join(" ")) + "</p></blockquote>");
        continue;
      }
      if(/^\s*\|.*\|\s*$/.test(line) && i + 1 < lines.length &&
         /^\s*\|[\s:|-]+\|\s*$/.test(lines[i+1])){
        var head = row(line);
        i += 2;
        var body = [];
        while(i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])){
          body.push(row(lines[i])); i++;
        }
        out.push('<div class="table-scroll"><table><thead><tr>' +
          head.map(function(c){ return "<th>" + inline(c) + "</th>"; }).join("") +
          "</tr></thead><tbody>" +
          body.map(function(r){
            return "<tr>" + r.map(function(c){ return "<td>" + inline(c) + "</td>"; }).join("") + "</tr>";
          }).join("") +
          "</tbody></table></div>");
        continue;
      }
      if(/^\s*[-*+]\s+/.test(line)){
        var ul = [];
        while(i < lines.length && /^\s*[-*+]\s+/.test(lines[i])){
          ul.push(lines[i].replace(/^\s*[-*+]\s+/,"")); i++;
        }
        flushList("ul", ul);
        continue;
      }
      if(/^\s*\d+\.\s+/.test(line)){
        var ol = [];
        while(i < lines.length && /^\s*\d+\.\s+/.test(lines[i])){
          ol.push(lines[i].replace(/^\s*\d+\.\s+/,"")); i++;
        }
        flushList("ol", ol);
        continue;
      }
      var para = [];
      while(i < lines.length && !/^\s*$/.test(lines[i]) &&
            !/^(#{1,6}\s|>|```|\s*[-*+]\s|\s*\d+\.\s)/.test(lines[i]) &&
            !/^(---|___|\*\*\*)\s*$/.test(lines[i]) &&
            !/^\s*\|.*\|\s*$/.test(lines[i])){
        para.push(lines[i]); i++;
      }
      if(para.length) out.push("<p>" + inline(para.join(" ")) + "</p>");
      else i++;
    }
    return out.join("\n");
  }

  /* ---------- state ---------- */
  var elToc = document.getElementById("toc");
  var elDoc = document.getElementById("doc");
  var elCrumb = document.getElementById("crumb");
  var elPager = document.getElementById("pager");
  var elQ = document.getElementById("q");
  var elChips = document.getElementById("chips");
  var filter = null;
  var current = DOCS[0].id;

  function store(k, v){ try{ localStorage.setItem(k, v); }catch(e){} }
  function load(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } }

  /* ---------- index ---------- */
  ORDER.forEach(function(theme){
    if(!DOCS.some(function(d){ return d.theme === theme; })) return;
    var b = document.createElement("button");
    b.className = "chip";
    b.textContent = LABELS[theme];
    b.setAttribute("aria-pressed","false");
    b.onclick = function(){
      filter = (filter === theme) ? null : theme;
      Array.prototype.forEach.call(elChips.children, function(c){
        c.setAttribute("aria-pressed", String(c === b && filter === theme));
      });
      buildToc();
    };
    elChips.appendChild(b);
  });

  function buildToc(){
    var term = elQ.value.trim().toLowerCase();
    var hits = DOCS.filter(function(d){
      if(filter && d.theme !== filter) return false;
      if(!term) return true;
      return (d.title + " " + d.num + " " + d.body).toLowerCase().indexOf(term) !== -1;
    });
    elToc.innerHTML = "";
    if(!hits.length){
      elToc.innerHTML = '<p class="no-hits">Nothing matches that.</p>';
      return;
    }
    var seen = null;
    hits.forEach(function(d){
      if(d.theme !== seen){
        seen = d.theme;
        var g = document.createElement("div");
        g.className = "toc-group";
        g.textContent = LABELS[d.theme];
        elToc.appendChild(g);
      }
      var a = document.createElement("a");
      a.href = "#" + d.id;
      a.dataset.theme = d.theme;
      a.dataset.id = d.id;
      a.innerHTML = '<span class="n">' + d.num + '</span><span>' +
        d.title.replace(/&/g,"&amp;").replace(/</g,"&lt;") + "</span>";
      if(d.id === current) a.setAttribute("aria-current","true");
      a.onclick = function(e){ e.preventDefault(); show(d.id); };
      elToc.appendChild(a);
    });
  }

  function show(id, noScroll){
    var idx = DOCS.findIndex(function(d){ return d.id === id; });
    if(idx < 0) idx = 0;
    var d = DOCS[idx];
    current = d.id;
    store("wa:last", d.id);
    elDoc.innerHTML = render(d.body);
    elCrumb.textContent = LABELS[d.theme] + " / " + d.num;
    document.title = d.title + " — Wisdom Archive";

    elPager.innerHTML = "";
    if(idx > 0) elPager.appendChild(link(DOCS[idx-1], "Previous", ""));
    if(idx < DOCS.length - 1) elPager.appendChild(link(DOCS[idx+1], "Next", "next"));

    Array.prototype.forEach.call(elToc.querySelectorAll("a"), function(a){
      if(a.dataset.id === id) a.setAttribute("aria-current","true");
      else a.removeAttribute("aria-current");
    });
    document.body.classList.remove("nav-open");
    if(!noScroll) window.scrollTo(0,0);
  }

  function link(d, label, cls){
    var a = document.createElement("a");
    a.href = "#" + d.id;
    if(cls) a.className = cls;
    a.innerHTML = '<span class="lbl">' + label + '</span><span class="ttl">' +
      d.title.replace(/&/g,"&amp;").replace(/</g,"&lt;") + "</span>";
    a.onclick = function(e){ e.preventDefault(); show(d.id); };
    return a;
  }

  /* ---------- chrome ---------- */
  document.getElementById("menu").onclick = function(){
    document.body.classList.toggle("nav-open");
  };
  document.getElementById("scrim").onclick = function(){
    document.body.classList.remove("nav-open");
  };
  elQ.oninput = buildToc;

  var scale = parseFloat(load("wa:scale") || "1");
  function applyScale(){
    document.documentElement.style.setProperty("--scale", scale.toFixed(2));
    store("wa:scale", String(scale));
  }
  document.getElementById("bigger").onclick = function(){
    scale = Math.min(1.5, scale + 0.08); applyScale();
  };
  document.getElementById("smaller").onclick = function(){
    scale = Math.max(0.8, scale - 0.08); applyScale();
  };
  applyScale();

  var saved = load("wa:theme");
  if(saved) document.documentElement.setAttribute("data-theme", saved);
  document.getElementById("theme").onclick = function(){
    var dark = matchMedia("(prefers-color-scheme:dark)").matches;
    var cur = document.documentElement.getAttribute("data-theme") || (dark ? "dark" : "light");
    var next = cur === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    store("wa:theme", next);
  };

  document.addEventListener("keydown", function(e){
    if(e.target.tagName === "INPUT") return;
    var idx = DOCS.findIndex(function(d){ return d.id === current; });
    if(e.key === "j" && idx < DOCS.length - 1) show(DOCS[idx+1].id);
    if(e.key === "k" && idx > 0) show(DOCS[idx-1].id);
    if(e.key === "/"){ e.preventDefault(); document.body.classList.add("nav-open"); elQ.focus(); }
  });

  buildToc();
  var start = (location.hash || "").slice(1) || load("wa:last") || DOCS[0].id;
  show(start, true);
})();
</script>
"""


def main():
    docs = collect()
    payload = json.dumps(docs, ensure_ascii=False).replace("</", "<\\/")
    html = HTML.replace("__DOCS__", payload)
    html = html.replace("__LABELS__", json.dumps(THEME_LABEL, ensure_ascii=False))
    OUT.write_text(html, encoding="utf-8")
    kb = OUT.stat().st_size / 1024
    print(f"wrote {OUT.relative_to(ROOT)}  —  {len(docs)} documents, {kb:.0f} KB")


if __name__ == "__main__":
    main()
