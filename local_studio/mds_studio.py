#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ SmartNotebook v3.6 — /zzsmartbook(mds) Marp & StackEdit Markdown Slide Engine
================================================================================
Compiles active user-authored sources into:
  1. 100% Marp-compatible 20-slide Markdown (.md) with YAML frontmatter, GFM tables,
     3D/chart image directives, and <!-- speaker notes --> (compatible with Marp CLI & StackEdit).
  2. Standalone Zero-CDN StackEdit + Marp Split-Pane Markdown Slide Studio (.html)
     with live Markdown editing, 4 Marp themes, F/ESC fullscreen, and 20-page 16:9 PDF print.
Pure Python 3 stdlib + Clean-Room W3C HTML5/CSS3/ES2024 ($0, Zero External CDN).
"""
from __future__ import annotations

import html as html_lib
import json
import pathlib
from typing import Any, Dict, List

import slide_studio_20 as slide20


def generate_marp_markdown(sources: List[Dict[str, Any]], topic: str, asset_prefix: str = "/assets") -> str:
    """Generate a full 20-slide Marp + StackEdit compatible Markdown Slide document (.md)."""
    plan = slide20.build_20_slides_plan(sources, topic)
    img_map = {
        "hero": f"{asset_prefix}/nb3_infog_hero_hanok.jpg",
        "cutaway": f"{asset_prefix}/nb3_infog_cutaway_hanok.jpg",
        "night": f"{asset_prefix}/nb3_slide_night_lantern.jpg",
        "global": f"{asset_prefix}/nb3_slide_global_heritage.jpg",
        "strategy": f"{asset_prefix}/nb3_slide_strategy_blueprint.jpg",
    }
    chart_map = {
        "donut": f"{asset_prefix}/chart_donut.png",
        "waterfall": f"{asset_prefix}/chart_waterfall.png",
        "radar": f"{asset_prefix}/chart_radar.png",
        "funnel": f"{asset_prefix}/chart_funnel.png",
        "night_curve": f"{asset_prefix}/chart_night_curve.png",
        "risk_quad": f"{asset_prefix}/chart_risk_quad.png",
        "scurve": f"{asset_prefix}/chart_scurve.png",
    }

    blocks: List[str] = [
        "---",
        "marp: true",
        "theme: default",
        "paginate: true",
        "size: 16:9",
        f"title: {topic}",
        "backgroundColor: #0B1326",
        "color: #F8FAFC",
        "---",
    ]

    for idx, sl in enumerate(plan["slides"]):
        no = sl["no"]
        if idx > 0:
            blocks.append("\n---\n")
        bg_hex = "#0B1326" if no <= 5 else ("#081B20" if no <= 11 else ("#10122A" if no <= 16 else "#0A162B"))
        blocks.append(f"<!-- _backgroundColor: {bg_hex} -->")
        if no in (1, 20):
            blocks.append("<!-- _class: lead -->")

        blocks.append(f"###### SLIDE {no:02d} / 20 · {sl.get('archetype', sl['layout'])}")
        blocks.append(f"# {sl['title']}" if no == 1 else f"## {sl['title']}")
        blocks.append("")
        blocks.append(f"> **핵심 결론** — {sl['keyMessage']}")
        blocks.append("")

        # Embed 300-DPI chart or 3D image via standard Marp Markdown syntax
        ck = sl.get("chart_key")
        ik = sl.get("image_key")
        if ck and ck in chart_map:
            blocks.append(f"![bg right:44% contain]({chart_map[ck]})")
            blocks.append("")
        elif ik and ik in img_map:
            blocks.append(f"![bg right:42%]({img_map[ik]})")
            blocks.append("")

        # Embed GFM Markdown Table for S12 & S18
        rows = sl.get("tableRows") or sl.get("matrixRows")
        if rows:
            blocks.append("| " + " | ".join(str(c) for c in rows[0]) + " |")
            blocks.append("| " + " | ".join("---" for _ in rows[0]) + " |")
            for r in rows[1:]:
                blocks.append("| " + " | ".join(str(c) for c in r) + " |")
            blocks.append("")
        else:
            for b in sl.get("bullets", []):
                blocks.append(f"- {b}")
            blocks.append("")

        note = sl.get("speakerNotes") or sl["keyMessage"]
        blocks.append(f"<!--\n[발표자 노트 Slide {no:02d}] {note}\n-->")

    return "\n".join(blocks).strip() + "\n"


def render_standalone_marp_html(marp_md: str, topic: str) -> str:
    """Compile a Marp Markdown string into a standalone Zero-CDN StackEdit + Marp Studio HTML file."""
    safe_md = json.dumps(marp_md, ensure_ascii=False).replace("</", "<\\/")
    title_esc = html_lib.escape(topic)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title_esc} — Marp × StackEdit 마크다운슬라이드 스튜디오</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family:'Malgun Gothic',system-ui,sans-serif; background:#040711; color:#f8fafc; height:100vh; display:flex; flex-direction:column; overflow:hidden; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:8px; padding:9px 16px; background:#0a1020; border-bottom:1px solid #1e2d4d; }}
  button, select {{ font-family:inherit; cursor:pointer; border:1px solid #24365a; background:#14203b; color:#f8fafc; padding:6px 10px; border-radius:8px; font-size:12px; font-weight:700; }}
  button.primary {{ background:linear-gradient(135deg,#2563eb,#0891b2); border:none; }}
  button.gold {{ background:linear-gradient(135deg,#d97706,#f59e0b); color:#070d1c; border:none; font-weight:900; }}
  .split {{ flex:1; display:grid; grid-template-columns:1fr 1.18fr; overflow:hidden; }}
  .split.only-r {{ grid-template-columns:0px 1fr; }}
  .pane {{ display:flex; flex-direction:column; overflow:hidden; border-right:1px solid #1e2d4d; }}
  .pane-hd {{ padding:8px 13px; background:#081020; border-bottom:1px solid #1e2d4d; display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap; }}
  textarea {{ flex:1; width:100%; border:none; outline:none; resize:none; background:#060c19; color:#e2e8f0; font-family:Consolas,'D2Coding',monospace; font-size:13px; line-height:1.62; padding:14px 16px; }}
  .stage-pane {{ flex:1; overflow-y:auto; padding:16px 20px; display:flex; flex-direction:column; align-items:center; gap:10px; }}
  .mslide {{ width:100%; max-width:1040px; aspect-ratio:16/9; border-radius:15px; overflow:hidden; box-shadow:0 24px 68px rgba(0,0,0,0.72); display:flex; flex-direction:column; position:relative; padding:26px 34px 18px; }}
  .mslide.th-dark {{ background:radial-gradient(circle at 86% 14%, rgba(34,211,238,0.16), transparent 50%), #0b1326; color:#f8fafc; --acc:#22d3ee; --gold:#fcd34d; --card:#14213d; }}
  .mslide.th-gaia {{ background:linear-gradient(135deg,#0f2942,#163e5c); color:#f8fafc; --acc:#38bdf8; --gold:#fde047; --card:rgba(255,255,255,0.09); }}
  .mslide.th-uncover {{ background:linear-gradient(135deg,#18122b,#2b1c48); color:#f8fafc; --acc:#c084fc; --gold:#fcd34d; --card:rgba(255,255,255,0.08); }}
  .mslide.th-ivory {{ background:#faf8f4; color:#0f172a; --acc:#0284c7; --gold:#b45309; --card:#ffffff; }}
  .mslide h6 {{ margin:0 0 4px; font-size:11px; color:var(--acc); letter-spacing:0.05em; text-transform:uppercase; }}
  .mslide h1 {{ margin:6px 0 12px; font-size:32px; font-weight:900; line-height:1.2; }}
  .mslide h2 {{ margin:4px 0 10px; font-size:24px; font-weight:900; line-height:1.22; }}
  .mslide blockquote {{ margin:0 0 12px; padding:9px 14px; border-left:4px solid var(--acc); background:var(--card); border-radius:8px; font-size:13.5px; color:var(--gold); font-weight:700; }}
  .mslide ul {{ margin:4px 0; padding-left:20px; font-size:14px; line-height:1.68; }}
  .mslide table {{ width:100%; border-collapse:collapse; font-size:12px; margin-top:6px; }}
  .mslide th {{ background:var(--acc); color:#040711; padding:7px 9px; text-align:left; font-weight:900; }}
  .mslide td {{ padding:7px 9px; border:1px solid rgba(148,163,184,0.28); background:var(--card); }}
  .mslide-body {{ flex:1; display:grid; gap:20px; align-items:center; min-height:0; }}
  .mslide-body.has-img {{ grid-template-columns:1.15fr 0.85fr; }}
  .mslide-img {{ width:100%; max-height:340px; object-fit:contain; border-radius:12px; border:1.5px solid var(--acc); background:rgba(6,11,23,0.6); }}
  .mfoot {{ display:flex; justify-content:space-between; font-size:10.5px; opacity:0.7; margin-top:auto; padding-top:8px; border-top:1px solid rgba(148,163,184,0.2); }}
  .notes {{ width:100%; max-width:1040px; background:#0b1326; border:1px solid #1e2d4d; border-left:4px solid #f59e0b; border-radius:10px; padding:9px 13px; font-size:12px; color:#cbd5e1; }}
  #printAll {{ display:none; }}
  @media print {{
    @page {{ size:13.333in 7.5in; margin:0; }}
    * {{ -webkit-print-color-adjust:exact !important; print-color-adjust:exact !important; }}
    header, .split {{ display:none !important; }}
    #printAll {{ display:block !important; }}
    #printAll .mslide {{ max-width:none; width:100vw; height:100vh; border-radius:0; box-shadow:none; page-break-after:always; }}
  }}
</style>
</head>
<body>
<header>
  <strong>📝 {title_esc} — Marp × StackEdit 마크다운슬라이드</strong>
  <div style="display:flex;gap:6px;flex-wrap:wrap">
    <select id="thSel" onchange="render()">
      <option value="th-dark">Marp Dark Luxury</option>
      <option value="th-gaia">Marp Gaia Deep</option>
      <option value="th-uncover">Marp Uncover Violet</option>
      <option value="th-ivory">Marp Editorial Ivory</option>
    </select>
    <button onclick="document.getElementById('sp').classList.toggle('only-r')">[ ⛶ 우측 Marp 집중 ]</button>
    <button class="gold" onclick="dlMd()">⬇ Marp .md 저장</button>
    <button class="primary" onclick="printAll()">🖨️ 20장 16:9 PDF</button>
  </div>
</header>
<div class="split" id="sp">
  <section class="pane">
    <div class="pane-hd"><strong>✍️ StackEdit 분할 마크다운 에디터</strong><span id="cnt">0 slides</span></div>
    <textarea id="mdEd" oninput="parseAndRender()"></textarea>
  </section>
  <section class="pane">
    <div class="pane-hd">
      <strong>📽️ Marp 실시간 16:9 슬라이드 프리뷰</strong>
      <div><button onclick="move(-1)">◀ 이전</button> <span id="pos">1/1</span> <button onclick="move(1)">다음 ▶</button></div>
    </div>
    <div class="stage-pane">
      <div class="mslide th-dark" id="canvas"></div>
      <div class="notes" id="notes"></div>
    </div>
  </section>
</div>
<section id="printAll"></section>
<script>
const INIT_MD = {safe_md};
let SLIDES = [], IDX = 0;
function esc(s){{ return String(s||'').replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c])); }}
function parseMarp(md){{
  let body = md.replace(/^---\\r?\\n[\\s\\S]*?\\r?\\n---\\r?\\n?/, '');
  return body.split(/\\r?\\n---\\r?\\n/).map(s=>s.trim()).filter(Boolean);
}}
function renderOne(raw, i, total){{
  let note = '';
  let clean = raw.replace(/<!--([\\s\\S]*?)-->/g, (_, inner) => {{ if(!inner.trim().startsWith('_')) note += inner.trim() + ' '; return ''; }});
  let imgUrl = '';
  clean = clean.replace(/!\\[[^\\]]*\\]\\(([^)]+)\\)/g, (_, u) => {{ imgUrl = u.trim(); return ''; }});
  const lines = clean.split(/\\r?\\n/);
  let html = '', inUl = false, tbl = [];
  const flushUl = () => {{ if(inUl){{ html += '</ul>'; inUl = false; }} }};
  const flushTbl = () => {{
    if(!tbl.length) return;
    const rows = tbl.filter(r => !/^\\|?[\\s:-]+\\|/.test(r.trim()));
    if(rows.length){{
      const cells = r => r.replace(/^\\||\\|$/g,'').split('|').map(x=>x.trim());
      html += '<table><thead><tr>' + cells(rows[0]).map(c=>`<th>${{esc(c)}}</th>`).join('') + '</tr></thead><tbody>' +
        rows.slice(1).map(r=>'<tr>'+cells(r).map(c=>`<td>${{esc(c)}}</td>`).join('')+'</tr>').join('') + '</tbody></table>';
    }}
    tbl = [];
  }};
  const inline = s => esc(s).replace(/\\*\\*(.+?)\\*\\*/g,'<b>$1</b>').replace(/`([^`]+)`/g,'<code>$1</code>');
  for(const l of lines){{
    const t = l.trim();
    if(t.startsWith('|')){{ flushUl(); tbl.push(t); continue; }} else flushTbl();
    if(!t){{ flushUl(); continue; }}
    if(t.startsWith('###### ')){{ flushUl(); html += `<h6>${{inline(t.slice(7))}}</h6>`; }}
    else if(t.startsWith('## ')){{ flushUl(); html += `<h2>${{inline(t.slice(3))}}</h2>`; }}
    else if(t.startsWith('# ')){{ flushUl(); html += `<h1>${{inline(t.slice(2))}}</h1>`; }}
    else if(t.startsWith('> ')){{ flushUl(); html += `<blockquote>${{inline(t.slice(2))}}</blockquote>`; }}
    else if(t.startsWith('- ')||t.startsWith('* ')){{ if(!inUl){{ html+='<ul>'; inUl=true; }} html+=`<li>${{inline(t.slice(2))}}</li>`; }}
    else {{ flushUl(); html += `<p>${{inline(t)}}</p>`; }}
  }}
  flushUl(); flushTbl();
  const bodyHtml = imgUrl ? `<div class="mslide-body has-img"><div>${{html}}</div><div><img class="mslide-img" src="${{esc(imgUrl)}}" alt="slide visual"/></div></div>` : `<div class="mslide-body"><div>${{html}}</div></div>`;
  return {{ html: bodyHtml + `<div class="mfoot"><span>/zzsmartbook(mds) · Marp × StackEdit Markdown Slide</span><span>${{String(i+1).padStart(2,'0')}} / ${{total}}</span></div>`, note }};
}}
function parseAndRender(){{ SLIDES = parseMarp(document.getElementById('mdEd').value); IDX = Math.min(IDX, Math.max(0, SLIDES.length-1)); document.getElementById('cnt').textContent = SLIDES.length + ' slides'; render(); }}
function render(){{
  const th = document.getElementById('thSel').value;
  const r = renderOne(SLIDES[IDX]||'', IDX, SLIDES.length);
  const c = document.getElementById('canvas'); c.className = 'mslide ' + th; c.innerHTML = r.html;
  document.getElementById('notes').textContent = r.note || '(발표자 노트 없음 — <!-- 노트 내용 --> 으로 추가 가능)';
  document.getElementById('pos').textContent = (IDX+1) + ' / ' + SLIDES.length;
}}
function move(d){{ IDX = Math.max(0, Math.min(SLIDES.length-1, IDX+d)); render(); }}
function dlMd(){{ const a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([document.getElementById('mdEd').value],{{type:'text/markdown;charset=utf-8'}})); a.download='marp_20slides.md'; a.click(); }}
function printAll(){{
  const th = document.getElementById('thSel').value;
  document.getElementById('printAll').innerHTML = SLIDES.map((s,i)=>`<div class="mslide ${{th}}">${{renderOne(s,i,SLIDES.length).html}}</div>`).join('');
  setTimeout(()=>window.print(),140);
}}
document.getElementById('mdEd').value = INIT_MD;
parseAndRender();
</script>
</body>
</html>'''
