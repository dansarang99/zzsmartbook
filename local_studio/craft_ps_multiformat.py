#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ SmartNotebook v3.5 — /zzdirect(ps) x /zzcraft(ps) Multiformat & Dual-Display Studio Engine
=============================================================================================
1. 15+ Archetype Interactive 20-Slide Beautiful.ai Web Deck (.html, Zero-CDN, all 7x 300-DPI charts & tables)
2. /zzdirect(ps) x /zzcraft(ps) Dual-Display Interactive Studio (.html):
   - Top unified toolbar + Left Direct Live Editor (live text, archetype & theme switcher)
   - Right Craft 7-Stage 20-Slide Master Preview + Expandable 20/20 Speaker Notes
   - Per-panel [ ⛶ 전체화면 ] + 16:9 20-Slide Print PDF + Beautiful.ai MCP Modal
3. 16:9 Widescreen Print-Ready 20-Page PDF Slide Exporter (.pdf, via headless msedge)
4. 1:1 Synchronized DOCX Lecture Handout & Presenter Script Exporter (.docx, MIT python-docx)
"""
from __future__ import annotations

import html as html_lib
import json
import pathlib
import tempfile
from typing import Any, Dict, List

import slide_studio_20 as slide20


_SLIDE_RENDERER_JS = r'''
  const SVGS = {
    spark: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2l2.6 7.4L22 12l-7.4 2.6L12 22l-2.6-7.4L2 12l7.4-2.6z"/></svg>',
    chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 20h18"/><rect x="5" y="11" width="3.5" height="9" rx="1"/><rect x="10.2" y="7" width="3.5" height="13" rx="1"/><rect x="15.5" y="3" width="3.5" height="17" rx="1"/></svg>',
    coin: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v10M9 10h6M9 14h6"/></svg>',
    layers: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 12 12 17 22 12"/><polyline points="2 17 12 22 22 17"/></svg>',
    hanok: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 11l10-7 10 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
    craft: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 20 9 12 22 4 9 12 2"/><line x1="4" y1="9" x2="20" y2="9"/></svg>',
    lantern: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="2" x2="12" y2="5"/><rect x="7" y="5" width="10" height="13" rx="5"/><line x1="7" y1="10" x2="17" y2="10"/><line x1="7" y1="14" x2="17" y2="14"/><line x1="12" y1="18" x2="12" y2="22"/></svg>',
    globe: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><line x1="3" y1="12" x2="21" y2="12"/></svg>',
    shield: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2l8 4v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6l8-4z"/><polyline points="9 12 11 14 15 10"/></svg>',
    brain: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="12" r="5"/><circle cx="15" cy="12" r="5"/><line x1="12" y1="5" x2="12" y2="19"/></svg>',
    timeline: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="2" y1="12" x2="22" y2="12"/><circle cx="5" cy="12" r="2.5" fill="currentColor"/><circle cx="12" cy="12" r="2.5" fill="currentColor"/><circle cx="19" cy="12" r="2.5" fill="currentColor"/></svg>',
    compass: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><polygon points="12 6 14.5 12 12 18 9.5 12" fill="currentColor"/></svg>',
    rocket: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2c3.5 3 5 7 4 13H8c-1-6 .5-10 4-13z"/><circle cx="12" cy="10" r="1.5"/><path d="M10 17l2 5 2-5"/></svg>',
    bulb: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18h6M10 21h4M12 2a6.5 6.5 0 0 0-4 11.6V16h8v-2.4A6.5 6.5 0 0 0 12 2z"/></svg>',
    person: '<svg viewBox="0 0 20 24" fill="currentColor"><circle cx="10" cy="5.5" r="3.6"/><rect x="4.5" y="10.5" width="11" height="11" rx="4.5"/></svg>'
  };
  function esc(s) { return String(s||'').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
  function picto(name, tone='cyan', sz='') { return `<span class="picto ${tone} ${sz}">${SVGS[name] || SVGS.spark}</span>`; }
  function chClass(no, themeOverride) {
    if (themeOverride && themeOverride !== 'auto') return themeOverride;
    return no <= 5 ? 'ch1' : (no <= 11 ? 'ch2' : (no <= 16 ? 'ch3' : 'ch4'));
  }
  function chTone(no) { return no <= 5 ? 'cyan' : (no <= 11 ? 'emerald' : (no <= 16 ? 'gold' : 'cobalt')); }
  function renderTableHTML(rows, hiCol) {
    if (!rows || !rows.length) return '';
    const hdr = rows[0].map((c, ci) => `<th class="${ci===hiCol?'hi-col':''}">${esc(c)}</th>`).join('');
    const body = rows.slice(1).map(r => `<tr>${r.map((c, ci) => `<td class="${ci===0?'col0':''} ${ci===hiCol?'hi-col':''}">${esc(c)}</td>`).join('')}</tr>`).join('');
    return `<table class="craft-tbl"><thead><tr>${hdr}</tr></thead><tbody>${body}</tbody></table>`;
  }

  function buildSlideHTML(sl, PAYLOAD) {
    const DATA = PAYLOAD.data, IMGS = PAYLOAD.images, CHARTS = PAYLOAD.charts || {};
    const no = sl.no, tone = chTone(no);

    if (sl.kind === 'cover') {
      const covIcons = [['spark','cyan'],['chart','emerald'],['globe','gold']];
      return `<div class="rail" style="background:#f59e0b"></div>
        <div class="cover-grid">
          <div>
            <div style="display:flex;align-items:center;gap:10px">${picto('hanok','gold','lg')}<span style="font-size:11.5px;font-weight:800;color:#67e8f9;letter-spacing:0.05em">ZZ DIRECT(PS) × CRAFT(PS) × BEAUTIFUL.AI · 20 SLIDES</span></div>
            <h1 class="cover-title">${esc(sl.title)}</h1>
            <p style="font-size:14px;color:#cbd5e1;line-height:1.55;margin:0 0 16px">${esc(sl.keyMessage)}</p>
            ${sl.bullets.slice(0,3).map((b,i) => `<div class="cover-pill">${picto(covIcons[i][0],covIcons[i][1],'sm')}<span>${esc(b)}</span></div>`).join('')}
          </div>
          <div>${IMGS.hero ? `<img class="lux-img" src="${IMGS.hero}" alt="Hero 3D"/>` : ''}</div>
        </div>
        <div class="s-foot"><span>생성: ${esc(PAYLOAD.created_at)} · 7종 300-DPI 차트 · 2종 네이티브 표 · 14종 픽토그램 · 5종 3D 비주얼</span><span>01 / 20</span></div>`;
    }

    if (sl.kind === 'closing') {
      const clIcons = [['bulb','cyan'],['shield','gold'],['rocket','emerald']];
      return `<div class="rail" style="background:#f59e0b"></div>
        <div class="cover-grid">
          <div>
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px">${picto('bulb','gold','lg')}<span style="font-size:12px;font-weight:800;color:#fcd34d">SLIDE 20 / 20 · ELI10 1분 비유 & 최종 의사결정</span></div>
            <h2 style="font-size:26px;margin:6px 0 16px;font-weight:900">${esc(sl.title)}</h2>
            ${sl.bullets.slice(0,3).map((b,i) => `<div class="cover-pill" style="padding:11px 13px;font-size:12.8px">${picto(clIcons[i][0],clIcons[i][1],'')}<span>${esc(b)}</span></div>`).join('')}
          </div>
          <div>${IMGS.hero ? `<img class="lux-img" src="${IMGS.hero}" alt="Closing 3D"/>` : ''}</div>
        </div>
        <div class="s-foot"><span>감사합니다 · ZZ SmartNotebook v3.5 (/zzdirect(ps) × /zzcraft(ps) × Beautiful.ai)</span><span>20 / 20</span></div>`;
    }

    let body = '';
    if (sl.kind === 'exec_summary') {
      const meta = [['① 핵심 기회 · 모멘텀','spark','emerald'],['② 원문 실측 핵심 수치','chart','cobalt'],['③ KILLCRITIC 선결 과제','shield','gold']];
      body = `<div class="grid-3">${meta.map((m,i) => `<div class="card" style="border-top:4px solid var(--${m[2]})"><div style="display:flex;align-items:center;gap:10px">${picto(m[1],m[2])}<strong>${m[0]}</strong></div><div style="font-size:13px;line-height:1.55;color:#e2e8f0">${esc(sl.bullets[i]||'')}</div></div>`).join('')}</div>
        <div class="card" style="flex-direction:row;align-items:center;gap:14px;background:#060b17;border-color:#22d3ee">${picto('compass','cyan')}<div style="flex:1;font-size:12.5px;color:#cbd5e1"><b style="color:#67e8f9">실행 기준선</b> — 15종 이상의 차트·표·다이어그램·픽토그램으로 검증 수치와 현장 전략을 입체 전개합니다.</div>${IMGS.strategy ? `<img src="${IMGS.strategy}" style="height:60px;border-radius:8px;border:1px solid #f59e0b"/>` : ''}</div>`;
    } else if (sl.kind === 'kpi4') {
      const kt = [['coin','cyan'],['globe','emerald'],['chart','gold'],['spark','cobalt']];
      body = `<div class="grid-2">${DATA.hero_kpis.slice(0,4).map((k,i) => `<div class="card" style="border-left:5px solid var(--${kt[i][1]})"><div style="display:flex;justify-content:space-between;align-items:center"><div><div style="font-size:12px;color:#cbd5e1;font-weight:700">${esc(k.label)} (${esc(k.cite)})</div><div style="font-size:31px;font-weight:900;color:var(--${kt[i][1]})">${esc(k.value)}</div></div>${picto(kt[i][0],kt[i][1],'lg')}</div><div style="font-size:12.4px;color:#e2e8f0">${esc(k.context)}</div></div>`).join('')}</div>`;
    } else if (sl.kind === 'chart_pct') {
      const tones = ['cyan','cobalt','gold','emerald'], icons = ['chart','hanok','lantern','globe'];
      body = `<div style="display:grid;grid-template-columns:1.45fr 0.85fr;gap:15px;align-items:stretch">
        <div class="card" style="justify-content:center;gap:6px"><div style="font-size:11px;font-weight:800;color:#67e8f9;margin-bottom:4px">BEAUTIFUL.AI 10-UNIT PICTOGRAM ARRAY</div>${DATA.pct_bars.slice(0,4).map((it,i) => {
          const lit = Math.max(1, Math.min(10, Math.round((it.value/100)*10)));
          const units = Array.from({length:10}, (_,u) => `<span class="unit-dot ${u<lit?'on-'+tones[i]:''}">${SVGS.person}</span>`).join('');
          return `<div class="picto-row-compact">${picto(icons[i],tones[i],'sm')}<strong style="font-size:12.5px">${esc(it.label)}</strong><div class="unit-strip">${units}</div><strong style="text-align:right;font-size:16px;color:var(--${tones[i]})">${it.value}%</strong></div>`;
        }).join('')}</div>
        <div class="card" style="background:#060b17;border-color:#22d3ee;align-items:center;justify-content:center">${CHARTS.donut ? `<img class="chart-img" src="${CHARTS.donut}" alt="300-DPI Donut Gauge"/>` : ''}</div>
      </div>`;
    } else if (sl.kind === 'chart_money') {
      body = `<div style="display:grid;grid-template-columns:1.55fr 0.78fr;gap:15px;align-items:stretch">
        <div class="card" style="align-items:center;justify-content:center">${CHARTS.waterfall ? `<img class="chart-img" src="${CHARTS.waterfall}" alt="300-DPI Economic Waterfall"/>` : ''}</div>
        <div class="card" style="background:#060b17;border-color:#f59e0b">${IMGS.night ? `<img class="lux-img" src="${IMGS.night}" alt="Night Economy"/>` : ''}<strong style="color:#fcd34d;font-size:13px">● 고부가가치 체류 경제 전환</strong><p style="margin:0;font-size:11.8px;color:#cbd5e1;line-height:1.5">야간 체류·공예·공연 결합형 모델이 단기 경유 소비 대비 2배 이상의 지역 부가가치 파급을 이끌어냅니다.</p></div>
      </div>`;
    } else if (sl.kind === 'arch5') {
      const at = [['globe','cobalt'],['brain','cobalt'],['layers','cyan'],['shield','gold'],['rocket','emerald']];
      body = `<div style="display:flex;flex-direction:column;gap:8px">${sl.bullets.slice(0,5).map((b,i) => `<div class="card ${i>=3?'hi':''}" style="flex-direction:row;align-items:center;padding:10px 14px">${picto(at[i][0],at[i][1],'sm')}<span class="pill" style="background:var(--${at[i][1]});color:#040711">L${i+1}</span><span style="font-size:12.8px;font-weight:${i>=3?800:500}">${esc(b)}</span></div>`).join('')}</div>`;
    } else if (sl.kind === 'cutaway') {
      const zt = [['hanok','emerald'],['craft','cyan'],['lantern','gold'],['compass','cobalt']], z = DATA.cutaway_zones.slice(0,4);
      body = `<div style="display:grid;grid-template-columns:1fr 1.55fr 1fr;gap:14px;align-items:center">
        <div style="display:flex;flex-direction:column;gap:12px">${[0,1].map(i=>`<div class="card"><div style="display:flex;align-items:center;gap:8px">${picto(zt[i][0],zt[i][1],'sm')}<strong style="color:var(--${zt[i][1]});font-size:12.5px">${z[i].no}. ${esc(z[i].title)}</strong></div><div style="font-size:11.8px;color:#e2e8f0">${esc(z[i].desc)}</div></div>`).join('')}</div>
        <div>${IMGS.cutaway ? `<img class="lux-img cutaway" src="${IMGS.cutaway}" alt="3D Cutaway"/>` : ''}</div>
        <div style="display:flex;flex-direction:column;gap:12px">${[2,3].map(i=>`<div class="card"><div style="display:flex;align-items:center;gap:8px">${picto(zt[i][0],zt[i][1],'sm')}<strong style="color:var(--${zt[i][1]});font-size:12.5px">${z[i].no}. ${esc(z[i].title)}</strong></div><div style="font-size:11.8px;color:#e2e8f0">${esc(z[i].desc)}</div></div>`).join('')}</div>
      </div>`;
    } else if (sl.kind === 'zone_radar' || sl.kind === 'zone_funnel' || sl.kind === 'zone_curve') {
      const cSrc = CHARTS[sl.chart_key] || '';
      const img = IMGS[sl.image_key] || IMGS.hero;
      const zic = [[sl.icon||'hanok', tone], ['chart','cyan'], ['shield','gold']];
      body = `<div style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:15px;align-items:stretch">
        <div class="card" style="background:#060b17;border-color:var(--acc);align-items:center;justify-content:center">${cSrc ? `<img class="chart-img" src="${cSrc}" alt="300-DPI Chart"/>` : ''}</div>
        <div style="display:flex;flex-direction:column;gap:9px;justify-content:space-between">
          ${sl.bullets.slice(0,3).map((b,i) => `<div class="card" style="flex-direction:row;align-items:center;gap:10px;padding:10px 12px">${picto(zic[i][0],zic[i][1],'sm')}<div style="font-size:12px;line-height:1.45">${esc(b)}</div></div>`).join('')}
          <div class="card" style="flex-direction:row;align-items:center;gap:10px;background:#060b17;border-color:#f59e0b;padding:10px 12px"><div style="flex:1;font-size:11.5px;color:#fcd34d;line-height:1.45"><b>● 현장 포인트</b><br/>${esc(sl.keyMessage)}</div>${img ? `<img src="${img}" style="width:138px;border-radius:8px;border:1px solid #f59e0b"/>` : ''}</div>
        </div>
      </div>`;
    } else if (sl.kind === 'zone_hub') {
      const p0 = (DATA.pct_bars[0]||{}).value || 70, p1 = (DATA.pct_bars[1]||{}).value || 28, p2 = (DATA.pct_bars[2]||{}).value || 25.4;
      const hubs = [['HUB 01','한옥마을 중심축','전통 건축·역사 앵커','hanok','emerald'],['HUB 02',`남부시장 (${p0}%)`,'야시장·청년몰·미식','lantern','gold'],['HUB 03',`덕진공원 (${p1}%)`,'생태 호수·야간 산책','globe','cyan'],['HUB 04',`객리단길 (${p2}%)`,'MZ 크래프트·카페','craft','cobalt']];
      body = `<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:11px">${hubs.map(h=>`<div class="card" style="border-top:4px solid var(--${h[4]});align-items:center;text-align:center">${picto(h[3],h[4])}<span style="font-size:10.5px;font-weight:800;color:var(--${h[4]})">${h[0]}</span><strong style="font-size:13.5px">${h[1]}</strong><span style="font-size:11.5px;color:#cbd5e1">${h[2]}</span></div>`).join('')}</div>
        <div class="card" style="flex-direction:row;align-items:center;gap:14px;background:#060b17;border-color:#f59e0b"><div style="flex:1;font-size:12px;line-height:1.6">${sl.bullets.slice(0,3).map(x=>`<div>● ${esc(x)}</div>`).join('')}</div>${IMGS.strategy ? `<img src="${IMGS.strategy}" style="width:210px;border-radius:10px;border:1px solid #f59e0b"/>` : ''}</div>`;
    } else if (sl.kind === 'cases_table') {
      body = `<div style="display:grid;grid-template-columns:1.85fr 0.72fr;gap:14px;align-items:stretch">
        <div class="card" style="padding:10px;justify-content:center">${renderTableHTML(sl.tableRows, 2)}</div>
        <div class="card" style="background:#060b17;border-color:#f59e0b">${IMGS.night ? `<img class="lux-img" src="${IMGS.night}" alt="Night"/>` : ''}<strong style="color:#fcd34d;font-size:13px">● 벤치마크 핵심 결론</strong><p style="margin:0;font-size:11.6px;color:#cbd5e1;line-height:1.5">네이티브 비교표로 4대 실증 축의 정량 지표와 전략 시사점을 한눈에 교차 대조했습니다.</p></div>
      </div>`;
    } else if (sl.kind === 'global_kr') {
      body = `<div style="display:grid;grid-template-columns:1fr 1.05fr 1fr;gap:14px;align-items:stretch">
        <div class="card hi"><div style="display:flex;align-items:center;gap:9px">${picto('globe','emerald')}<strong style="color:#10b981;font-size:14.5px">글로벌 선도 진영 동향</strong></div>${sl.bullets.slice(0,2).map(x=>`<p style="margin:4px 0;font-size:12.4px;line-height:1.55">● ${esc(x)}</p>`).join('')}</div>
        <div class="card" style="background:#060b17;border-color:#22d3ee;justify-content:center;text-align:center">${IMGS.global ? `<img class="lux-img" src="${IMGS.global}" alt="Global Globe"/>` : ''}<strong style="color:#67e8f9;font-size:13px">● 글로벌 K-헤리티지 네트워크</strong><p style="margin:0;font-size:11.5px;color:#cbd5e1">해외 유네스코 문화지구와 한국의 지역 문화 자산을 표준 데이터·체류 경험으로 연결</p></div>
        <div class="card warn"><div style="display:flex;align-items:center;gap:9px">${picto('hanok','gold')}<strong style="color:#fcd34d;font-size:14.5px">한국 · 지역 생태계 포지션</strong></div>${sl.bullets.slice(2,4).map(x=>`<p style="margin:4px 0;font-size:12.4px;line-height:1.55">● ${esc(x)}</p>`).join('')}</div>
      </div>`;
    } else if (sl.kind === 'split_contrast') {
      body = `<div class="grid-2">
        <div class="card hi"><div style="display:flex;align-items:center;gap:10px">${picto('spark','emerald')}<strong style="font-size:16px;color:#10b981">확인된 기회 · 성장 모멘텀</strong></div>${sl.bullets.slice(0,2).map(x=>`<p style="margin:6px 0;font-size:13.2px;line-height:1.6">● ${esc(x)}</p>`).join('')}</div>
        <div class="card warn"><div style="display:flex;align-items:center;gap:10px">${picto('shield','gold')}<strong style="font-size:16px;color:#fcd34d">현장 제약 · 병목 현실</strong></div>${sl.bullets.slice(2,4).map(x=>`<p style="margin:6px 0;font-size:13.2px;line-height:1.6">● ${esc(x)}</p>`).join('')}</div>
      </div>`;
    } else if (sl.kind === 'killcritic') {
      const meta = [['shield','rose','risk'],['coin','gold','warn'],['layers','rose','risk'],['rocket','emerald','hi']];
      body = `<div style="display:grid;grid-template-columns:0.92fr 1.15fr;gap:15px;align-items:stretch">
        <div class="card" style="background:#060b17;border-color:#fb7185;align-items:center;justify-content:center">${CHARTS.risk_quad ? `<img class="chart-img" src="${CHARTS.risk_quad}" alt="2x2 Risk Quadrant"/>` : ''}</div>
        <div style="display:flex;flex-direction:column;gap:8px;justify-content:center">${sl.bullets.slice(0,4).map((b,i) => `<div class="card ${meta[i][2]}" style="flex-direction:row;align-items:center;gap:10px;padding:10px 12px">${picto(meta[i][0],meta[i][1],'sm')}<div style="font-size:12px;line-height:1.45">${esc(b)}</div></div>`).join('')}</div>
      </div>`;
    } else if (sl.kind === 'x10think') {
      const meta = [['① 숨은 전제 점검','bulb','cobalt'],['② 1차 직접 병목','brain','emerald'],['③ 2차 생태계 파급','rocket','gold']];
      body = `<div class="grid-3">${meta.map((m,i) => `<div class="card" style="border-top:4px solid var(--${m[2]});align-items:center;text-align:center">${picto(m[1],m[2],'lg')}<strong style="color:var(--${m[2]});font-size:14.5px">${m[0]}</strong><p style="margin:4px 0 0;font-size:12.6px;line-height:1.58;text-align:left">${esc(sl.bullets[i]||'')}</p></div>`).join('')}</div>`;
    } else if (sl.kind === 'timeline') {
      const ti = [['spark','cyan'],['hanok','cobalt'],['craft','emerald'],['globe','gold'],['rocket','cyan']];
      body = `<div class="card" style="background:#060b17;border-color:#22d3ee;padding:8px;align-items:center">${CHARTS.scurve ? `<img class="chart-img" style="max-height:155px" src="${CHARTS.scurve}" alt="S-Curve"/>` : ''}</div>
        <div style="display:grid;grid-template-columns:repeat(${Math.min(5,DATA.timeline.length)},1fr);gap:10px">${DATA.timeline.slice(0,5).map((t,i) => `<div class="card" style="border-top:4px solid var(--${ti[i%5][1]});padding:10px 11px"><div style="display:flex;align-items:center;gap:7px">${picto(ti[i%5][0],ti[i%5][1],'sm')}<strong style="font-size:13.5px;color:var(--${ti[i%5][1]})">${esc(t.period)}</strong></div><p style="margin:4px 0 0;font-size:11.3px;line-height:1.45;color:#e2e8f0">${esc(t.event)}</p></div>`).join('')}</div>`;
    } else if (sl.kind === 'alt3_matrix') {
      const meta = [['A안 · 선검증 경량형','compass','cobalt'],['B안 · 하이브리드 균형 (추천)','rocket','emerald'],['C안 · 플랫폼 전면 주도','globe','gold']];
      body = `<div class="grid-3">${meta.map((m,i) => `<div class="card ${i===1?'hi':''}" style="flex-direction:row;align-items:center;gap:10px;padding:10px 12px">${picto(m[1],m[2],'sm')}<div><strong style="color:var(--${m[2]});font-size:12.5px">${m[0]}</strong><div style="font-size:11px;color:#cbd5e1">${esc((sl.bullets[i]||'').slice(0,44))}</div></div></div>`).join('')}</div>
        <div class="card" style="padding:10px">${renderTableHTML(sl.matrixRows, 2)}</div>`;
    } else {
      const rm = [['rocket','emerald'],['layers','cobalt'],['globe','gold']];
      body = `<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1.15fr;gap:12px;align-items:stretch">
        ${[0,1,2].map(i=>`<div class="card" style="border-top:4px solid var(--${rm[i][1]})"><div style="display:flex;align-items:center;gap:8px">${picto(rm[i][0],rm[i][1],'sm')}<strong style="color:var(--${rm[i][1]})">STEP P${i}</strong></div><div style="font-size:12px;line-height:1.5">${esc(sl.bullets[i]||'')}</div></div>`).join('')}
        <div class="card" style="background:#060b17;border-color:#f59e0b;justify-content:center">${IMGS.strategy ? `<img class="lux-img" src="${IMGS.strategy}" alt="Strategy"/>` : ''}</div>
      </div>
      <div class="card hi" style="flex-direction:row;align-items:center;gap:12px;padding:11px 16px">${picto('shield','emerald')}<strong style="color:#67e8f9;font-size:13.2px">${esc(sl.bullets[3]||'')}</strong></div>`;
    }

    return `<div class="rail"></div>
      <div class="s-hdr">
        <div>
          <div class="s-kicker">SLIDE ${String(no).padStart(2,'0')} / 20  ·  ${esc(sl.archetype || sl.layout)}</div>
          <h2 class="s-title">${esc(sl.title)}</h2>
        </div>
        ${picto(sl.icon||'spark', tone, 'lg')}
      </div>
      <div class="s-assert">●  핵심 결론  |  ${esc(sl.keyMessage)}</div>
      <div class="s-body">${body}</div>
      <div class="s-foot"><span>ZZ SmartNotebook v3.5 · /zzdirect(ps) × /zzcraft(ps) × Beautiful.ai · ${esc(PAYLOAD.topic)}</span><span>${String(no).padStart(2,'0')} / 20</span></div>`;
  }
'''

_SHARED_SLIDE_CSS = r'''
  :root {
    --bg:#040711; --chrome:#0a1020; --bd:#1e2d4d; --txt:#f8fafc; --mut:#94a3b8;
    --cyan:#22d3ee; --gold:#f59e0b; --gold-lt:#fcd34d; --emerald:#10b981;
    --cobalt:#3b82f6; --rose:#fb7185;
  }
  * { box-sizing:border-box; }
  .slide {
    width:100%; aspect-ratio:16/9; border-radius:15px; overflow:hidden;
    box-shadow:0 24px 70px rgba(0,0,0,0.72); color:#f8fafc;
    display:flex; flex-direction:column; position:relative;
  }
  .slide.ch1 { background:radial-gradient(circle at 85% 15%, rgba(34,211,238,0.16), transparent 50%), #0b1326; --card:#14213d; --acc:#22d3ee; }
  .slide.ch2 { background:radial-gradient(circle at 85% 15%, rgba(16,185,129,0.16), transparent 50%), #081b20; --card:#102b33; --acc:#10b981; }
  .slide.ch3 { background:radial-gradient(circle at 85% 15%, rgba(245,158,11,0.15), transparent 50%), #10122a; --card:#1a1f45; --acc:#f59e0b; }
  .slide.ch4 { background:radial-gradient(circle at 85% 15%, rgba(103,232,249,0.16), transparent 50%), #0a162b; --card:#14213d; --acc:#67e8f9; }
  .slide.ivory { background:#faf8f4; color:#0f172a; --card:#ffffff; --acc:#0284c7; }
  .slide.ivory .s-hdr { background:#0b1326; color:#f8fafc; }
  .slide.ivory .s-assert { background:#e0f2fe; color:#0c4a6e; }
  .slide.ivory .card { color:#0f172a; border-color:#cbd5e1; }
  .slide.ivory .card div, .slide.ivory .card p, .slide.ivory .card span { color:#1e293b !important; }

  .rail { position:absolute; left:0; top:0; bottom:0; width:9px; background:var(--acc); z-index:3; }
  .s-hdr { background:#060b17; border-bottom:3px solid var(--gold); padding:12px 24px 10px 30px; display:flex; justify-content:space-between; align-items:center; gap:12px; }
  .s-kicker { font-size:10.5px; font-weight:800; color:#67e8f9; letter-spacing:0.04em; text-transform:uppercase; }
  .s-title { margin:3px 0 0; font-size:clamp(16px,1.85vw,25px); font-weight:900; letter-spacing:-0.02em; line-height:1.2; }
  .s-assert { margin:10px 24px 8px 30px; padding:8px 14px; border-radius:9px; background:var(--card); border:1px solid var(--acc); font-size:12.4px; font-weight:800; color:var(--gold-lt); }
  .s-body { flex:1; min-height:0; padding:4px 24px 8px 30px; display:flex; flex-direction:column; justify-content:center; gap:10px; overflow:hidden; }
  .s-body > div { min-height:0; max-height:100%; }
  .s-foot { padding:5px 24px 9px 30px; display:flex; justify-content:space-between; font-size:10px; color:#94a3b8; }

  .picto { width:42px; height:42px; border-radius:11px; display:inline-flex; align-items:center; justify-content:center; background:rgba(34,211,238,0.14); border:1.5px solid rgba(34,211,238,0.6); color:#22d3ee; flex-shrink:0; }
  .picto.lg { width:48px; height:48px; border-radius:13px; }
  .picto.sm { width:32px; height:32px; border-radius:8px; }
  .picto.gold { background:rgba(245,158,11,0.15); border-color:rgba(245,158,11,0.65); color:#f59e0b; }
  .picto.emerald { background:rgba(16,185,129,0.15); border-color:rgba(16,185,129,0.65); color:#10b981; }
  .picto.cobalt { background:rgba(59,130,246,0.15); border-color:rgba(59,130,246,0.65); color:#3b82f6; }
  .picto.rose { background:rgba(251,113,133,0.15); border-color:rgba(251,113,133,0.65); color:#fb7185; }
  .picto svg { width:62%; height:62%; }

  .lux-img { width:100%; border-radius:12px; border:1.5px solid rgba(245,158,11,0.55); box-shadow:0 12px 32px rgba(0,0,0,0.5); display:block; object-fit:cover; }
  .lux-img.cutaway { background:#faf8f4; padding:5px; border-color:#22d3ee; }
  .chart-img { max-width:100%; max-height:335px; width:auto; height:auto; object-fit:contain; display:block; margin:0 auto; }

  .cover-grid { flex:1; display:grid; grid-template-columns:1.05fr 0.95fr; gap:24px; align-items:center; padding:24px 32px 16px 40px; }
  .cover-title { font-size:clamp(22px,2.8vw,38px); font-weight:900; margin:10px 0; line-height:1.18; }
  .cover-pill { display:flex; align-items:center; gap:9px; background:var(--card); border:1px solid var(--acc); border-radius:10px; padding:8px 11px; margin-bottom:7px; font-weight:700; font-size:12.5px; }

  .grid-3 { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
  .grid-2 { display:grid; grid-template-columns:repeat(2,1fr); gap:12px; }
  .card { background:var(--card); border:1px solid rgba(148,163,184,0.22); border-radius:12px; padding:13px 14px; display:flex; flex-direction:column; gap:7px; }
  .card.hi { border-color:var(--emerald); background:#0d2e28; }
  .card.warn { border-color:var(--gold); background:#2d1f0e; }
  .card.risk { border-color:var(--rose); background:#2e1320; }

  .picto-row-compact { display:grid; grid-template-columns:34px 108px 1fr 56px; align-items:center; gap:8px; padding:6px 0; }
  .unit-strip { display:flex; gap:3px; align-items:center; }
  .unit-dot { width:19px; height:22px; color:#334155; }
  .unit-dot.on-cyan { color:#22d3ee; }
  .unit-dot.on-cobalt { color:#3b82f6; }
  .unit-dot.on-gold { color:#f59e0b; }
  .unit-dot.on-emerald { color:#10b981; }

  .craft-tbl { width:100%; border-collapse:collapse; font-size:11.6px; }
  .craft-tbl th { background:#2563eb; color:#040711; font-weight:900; padding:8px 9px; text-align:left; border:1px solid #293b5f; }
  .craft-tbl th.hi-col { background:#10b981; color:#040711; }
  .craft-tbl td { padding:8px 9px; border:1px solid #293b5f; color:#f8fafc; background:#111d36; line-height:1.42; }
  .craft-tbl tr:nth-child(odd) td { background:#14213d; }
  .craft-tbl td.col0 { color:#fcd34d; font-weight:800; }
  .craft-tbl td.hi-col { background:#0d2e28 !important; color:#67e8f9; font-weight:800; }
'''


def render_web_deck_html(payload: Dict[str, Any]) -> str:
    """Render standalone 20-slide Beautiful.ai Smart Slides HTML Web Deck with 15+ visual archetypes."""
    safe_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    title_esc = html_lib.escape(payload["topic"])
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title_esc} — 20장 다양화 풀컬러 웹덱 (/zzdirect(ps) × /zzcraft(ps))</title>
<style>
  {_SHARED_SLIDE_CSS}
  body {{ margin:0; font-family:"Malgun Gothic",system-ui,sans-serif; background:var(--bg); color:var(--txt); min-height:100vh; display:flex; flex-direction:column; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; padding:10px 18px; background:var(--chrome); border-bottom:1px solid var(--bd); }}
  .pill {{ padding:4px 10px; border-radius:999px; font-size:11.5px; font-weight:800; background:rgba(34,211,238,0.14); color:var(--cyan); border:1px solid rgba(34,211,238,0.35); }}
  .pill.gold {{ background:rgba(245,158,11,0.14); color:var(--gold-lt); border-color:rgba(245,158,11,0.4); }}
  button, a.btn {{ font-family:inherit; cursor:pointer; border:1px solid var(--bd); background:#14203b; color:var(--txt); padding:7px 11px; border-radius:9px; font-size:12px; font-weight:700; text-decoration:none; display:inline-flex; align-items:center; gap:5px; }}
  button.primary {{ background:linear-gradient(135deg,#2563eb,#0891b2); border-color:transparent; }}
  button.gold {{ background:linear-gradient(135deg,#d97706,#f59e0b); color:#090f1e; border-color:transparent; }}
  .stage-wrap {{ flex:1; display:flex; align-items:center; justify-content:center; padding:14px; }}
  .stage-wrap .slide {{ width:min(1220px, 96vw); }}
  .stage-wrap.pseudo-fs {{ position:fixed; inset:0; z-index:9999; background:#02050c; padding:18px; }}
  .nav-bar {{ padding:9px 18px 11px; background:var(--chrome); border-top:1px solid var(--bd); display:flex; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap; }}
  .thumbs {{ display:flex; gap:4px; overflow-x:auto; max-width:72vw; }}
  .th {{ padding:4px 8px; font-size:11px; border-radius:7px; }}
  .th.active {{ background:#2563eb; border-color:#22d3ee; color:#fff; }}
  .modal-bg {{ position:fixed; inset:0; background:rgba(2,6,23,0.82); display:none; align-items:center; justify-content:center; z-index:10000; padding:18px; }}
  .modal-bg.open {{ display:flex; }}
  .modal {{ width:min(820px,94vw); max-height:82vh; background:#0d1527; border:1px solid var(--cyan); border-radius:15px; display:flex; flex-direction:column; overflow:hidden; }}
  .modal pre {{ flex:1; margin:0; padding:16px; overflow:auto; font-size:12px; line-height:1.55; color:#e2e8f0; white-space:pre-wrap; }}
  #printDeck {{ display:none; }}
  @media print {{
    @page {{ size:13.333in 7.5in; margin:0; }}
    * {{ -webkit-print-color-adjust:exact !important; print-color-adjust:exact !important; }}
    header, .stage-wrap, .nav-bar, .modal-bg {{ display:none !important; }}
    #printDeck {{ display:block !important; }}
    #printDeck .slide {{ width:100vw; height:100vh; border-radius:0; box-shadow:none; page-break-after:always; break-after:page; }}
  }}
</style>
</head>
<body>
<header>
  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
    <span class="pill">/zzdirect(ps) × /zzcraft(ps) × Beautiful.ai</span>
    <span class="pill gold">15+ 아키타입 · 7종 300-DPI 차트 · 2종 표</span>
    <strong style="font-size:14px">{title_esc}</strong>
  </div>
  <div style="display:flex;gap:6px;flex-wrap:wrap">
    <button type="button" class="gold" id="btnMcp">🔗 Beautiful.ai MCP 프롬프트</button>
    <button type="button" class="primary" id="btnPrint">🖨️ 20장 16:9 PDF 인쇄</button>
    <button type="button" id="btnFs">[ ⛶ 전체화면 (F) ]</button>
  </div>
</header>
<main class="stage-wrap" id="stageWrap"><section class="slide ch1" id="slideCanvas"></section></main>
<section id="printDeck"></section>
<footer class="nav-bar">
  <div style="display:flex;gap:7px;align-items:center"><button type="button" id="btnPrev">◀ 이전</button><span id="counter" style="font-size:13px;font-weight:800;min-width:66px;text-align:center">01 / 20</span><button type="button" id="btnNext">다음 ▶</button></div>
  <div class="thumbs" id="thumbStrip"></div>
  <span style="font-size:11px;color:var(--mut)">← / → 이동 · F 전체화면 · 외부 CDN 0건</span>
</footer>
<div class="modal-bg" id="mcpModal"><div class="modal"><div style="padding:12px 16px;border-bottom:1px solid var(--bd);display:flex;justify-content:space-between;align-items:center"><strong>🔗 Beautiful.ai 원격 MCP 20장 프롬프트</strong><div style="display:flex;gap:6px"><button type="button" class="gold" id="btnCopyMcp">📋 복사</button><button type="button" id="btnCloseMcp">닫기</button></div></div><pre id="mcpPre"></pre></div></div>
<script>
(function(){{
  "use strict";
  const PAYLOAD = {safe_json};
  const SLIDES = PAYLOAD.slides;
  {_SLIDE_RENDERER_JS}
  let idx = 0;
  const canvas = document.getElementById('slideCanvas');
  const thumbs = document.getElementById('thumbStrip');
  const counter = document.getElementById('counter');
  function render() {{
    const sl = SLIDES[idx];
    canvas.className = 'slide ' + chClass(sl.no, 'auto');
    canvas.innerHTML = buildSlideHTML(sl, PAYLOAD);
    counter.textContent = String(sl.no).padStart(2,'0') + ' / ' + SLIDES.length;
    thumbs.innerHTML = SLIDES.map((s,i) => `<button type="button" class="th ${{i===idx?'active':''}}" data-i="${{i}}">S${{String(s.no).padStart(2,'0')}}</button>`).join('');
    thumbs.querySelectorAll('.th').forEach(b => b.onclick = () => {{ idx = parseInt(b.dataset.i,10); render(); }});
  }}
  function populatePrintDeck() {{
    document.getElementById('printDeck').innerHTML = SLIDES.map(sl => `<section class="slide ${{chClass(sl.no,'auto')}}">${{buildSlideHTML(sl, PAYLOAD)}}</section>`).join('');
  }}
  window.__populatePrintDeck = populatePrintDeck;
  document.getElementById('btnPrev').onclick = () => {{ idx = Math.max(0, idx-1); render(); }};
  document.getElementById('btnNext').onclick = () => {{ idx = Math.min(SLIDES.length-1, idx+1); render(); }};
  document.getElementById('btnPrint').onclick = () => {{ populatePrintDeck(); setTimeout(() => window.print(), 120); }};
  const sw = document.getElementById('stageWrap');
  document.getElementById('btnFs').onclick = () => document.fullscreenElement ? document.exitFullscreen() : sw.requestFullscreen().catch(()=>sw.classList.toggle('pseudo-fs'));
  const modal = document.getElementById('mcpModal');
  document.getElementById('mcpPre').textContent = PAYLOAD.mcp_prompt;
  document.getElementById('btnMcp').onclick = () => modal.classList.add('open');
  document.getElementById('btnCloseMcp').onclick = () => modal.classList.remove('open');
  document.getElementById('btnCopyMcp').onclick = () => navigator.clipboard && navigator.clipboard.writeText(PAYLOAD.mcp_prompt);
  window.addEventListener('keydown', e => {{
    if (e.key==='ArrowRight'||e.key===' ') {{ e.preventDefault(); idx=Math.min(SLIDES.length-1,idx+1); render(); }}
    else if (e.key==='ArrowLeft') {{ e.preventDefault(); idx=Math.max(0,idx-1); render(); }}
    else if (e.key==='f'||e.key==='F') document.getElementById('btnFs').click();
  }});
  populatePrintDeck();
  render();
}})();
</script>
</body>
</html>'''


def render_direct_craft_dual_studio_html(sources: List[Dict[str, Any]], topic: str) -> str:
    """
    TigerOS Dual-Display Standard:
    Top Common Bar -> Left (/zzdirect(ps) Live Direct Editor) | Right (/zzcraft(ps) 7-Stage Craft Preview + Notes)
    Each pane has [ ⛶ 전체화면 ] toggle, live archetype/theme/text editing, and 20-slide 16:9 PDF export.
    """
    payload = slide20.build_shared_deck_payload(sources, topic)
    safe_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    title_esc = html_lib.escape(topic)

    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title_esc} — /zzdirect(ps) × /zzcraft(ps) Dual-Display 마스터 스튜디오</title>
<style>
  {_SHARED_SLIDE_CSS}
  body {{ margin:0; font-family:"Malgun Gothic",system-ui,sans-serif; background:var(--bg); color:var(--txt); height:100vh; display:flex; flex-direction:column; overflow:hidden; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; padding:9px 16px; background:var(--chrome); border-bottom:1px solid var(--bd); }}
  .pill {{ padding:4px 10px; border-radius:999px; font-size:11px; font-weight:800; background:rgba(34,211,238,0.14); color:var(--cyan); border:1px solid rgba(34,211,238,0.35); }}
  .pill.gold {{ background:rgba(245,158,11,0.14); color:var(--gold-lt); border-color:rgba(245,158,11,0.4); }}
  button {{ font-family:inherit; cursor:pointer; border:1px solid var(--bd); background:#14203b; color:var(--txt); padding:6px 10px; border-radius:8px; font-size:11.8px; font-weight:700; }}
  button:hover {{ border-color:var(--cyan); }}
  button.primary {{ background:linear-gradient(135deg,#2563eb,#0891b2); border-color:transparent; }}
  button.gold {{ background:linear-gradient(135deg,#d97706,#f59e0b); color:#090f1e; border-color:transparent; }}

  .dual-grid {{ flex:1; display:grid; grid-template-columns:390px 1fr; overflow:hidden; }}
  .dual-grid.only-left {{ grid-template-columns:1fr 0px; }}
  .dual-grid.only-right {{ grid-template-columns:0px 1fr; }}
  .pane {{ display:flex; flex-direction:column; overflow:hidden; border-right:1px solid var(--bd); }}
  .pane:last-child {{ border-right:none; }}
  .pane-hd {{ padding:9px 14px; background:#091022; border-bottom:1px solid var(--bd); display:flex; justify-content:space-between; align-items:center; gap:8px; }}
  .pane-bd {{ flex:1; overflow-y:auto; padding:12px 14px; }}

  .lbl {{ display:block; font-size:11px; font-weight:800; color:#67e8f9; margin:9px 0 4px; }}
  .inp, textarea.inp, select.inp {{ width:100%; background:#081020; border:1px solid var(--bd); color:#f8fafc; border-radius:8px; padding:7px 9px; font-family:inherit; font-size:12px; outline:none; }}
  .inp:focus {{ border-color:var(--cyan); }}
  textarea.inp {{ resize:vertical; min-height:56px; line-height:1.45; }}

  .slide-list {{ display:grid; grid-template-columns:repeat(5,1fr); gap:4px; margin-bottom:10px; }}
  .sbtn {{ padding:5px 4px; font-size:11px; border-radius:7px; text-align:center; }}
  .sbtn.active {{ background:#2563eb; border-color:#22d3ee; }}

  .craft-stage {{ padding:14px 18px; display:flex; flex-direction:column; gap:10px; align-items:center; }}
  .craft-stage .slide {{ max-width:1060px; }}
  .notes-box {{ width:100%; max-width:1060px; background:#0b1326; border:1px solid var(--bd); border-left:4px solid var(--gold); border-radius:10px; padding:10px 14px; font-size:12.2px; color:#cbd5e1; line-height:1.55; }}

  #printDeck {{ display:none; }}
  @media print {{
    @page {{ size:13.333in 7.5in; margin:0; }}
    * {{ -webkit-print-color-adjust:exact !important; print-color-adjust:exact !important; }}
    header, .dual-grid {{ display:none !important; }}
    #printDeck {{ display:block !important; }}
    #printDeck .slide {{ width:100vw; height:100vh; border-radius:0; box-shadow:none; page-break-after:always; break-after:page; }}
  }}
</style>
</head>
<body>
<header>
  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
    <span class="pill">⚡ /zzdirect(ps) × 🏛️ /zzcraft(ps) Dual-Display</span>
    <span class="pill gold">15+ 아키타입 실시간 편집 · 7종 300-DPI 차트 · 20/20 노트</span>
    <strong style="font-size:13.5px">{title_esc}</strong>
  </div>
  <div style="display:flex;gap:6px;flex-wrap:wrap">
    <button type="button" onclick="setSplit('dual')">🔀 Dual 분할</button>
    <button type="button" onclick="setSplit('left')">[ ⛶ 좌측 Direct 전체화면 ]</button>
    <button type="button" onclick="setSplit('right')">[ ⛶ 우측 Craft 전체화면 ]</button>
    <button type="button" class="primary" onclick="printAll20()">🖨️ 20장 16:9 PDF 인쇄</button>
  </div>
</header>

<main class="dual-grid" id="dualGrid">
  <!-- LEFT: /zzdirect(ps) LIVE REALTIME EDITOR -->
  <section class="pane">
    <div class="pane-hd">
      <strong style="font-size:12.5px;color:#67e8f9">⚡ 좌측 · /zzdirect(ps) 실시간 편집 & 표현 전환</strong>
      <span id="directIdxBadge" class="pill">S01 / 20</span>
    </div>
    <div class="pane-bd">
      <div class="slide-list" id="slideGrid"></div>

      <label class="lbl">🎨 테마 팔레트 즉시 전환</label>
      <select id="edTheme" class="inp" onchange="renderCraft()">
        <option value="auto" selected>챕터별 자동 다크 럭셔리 (4색 순환)</option>
        <option value="ch1">Midnight Obsidian (딥 네이비 × 시안)</option>
        <option value="ch2">Deep Emerald-Teal (에메랄드 × 골드)</option>
        <option value="ch3">Royal Indigo (인디고 × 로즈골드)</option>
        <option value="ivory">Editorial Ivory (밝은 잡지 화이트)</option>
      </select>

      <label class="lbl">🧩 콘텐츠 표현 아키타입 즉시 변경</label>
      <select id="edKind" class="inp" onchange="applyKindChange()">
        <option value="cover">L01 · 3D 히어로 표지</option>
        <option value="exec_summary">L02 · 3열 임원 요약 + 블루프린트</option>
        <option value="kpi4">L03 · 2×2 빅넘버 KPI 픽토그램</option>
        <option value="chart_pct">L04 · 10-유닛 픽토그램 + 300-DPI 도넛 게이지</option>
        <option value="chart_money">L05 · 300-DPI 경제 워터폴 차트 + 야간 3D</option>
        <option value="arch5">L06 · 5계층 가치사슬 스택</option>
        <option value="cutaway">L07 · 3D 건축 컷어웨이 도해</option>
        <option value="zone_radar">L08 · 300-DPI 6축 역량 레이더 차트</option>
        <option value="zone_funnel">L09 · 300-DPI 4단계 전환 퍼널 차트</option>
        <option value="zone_curve">L10 · 300-DPI 주간 vs 야간 체류 곡선</option>
        <option value="zone_hub">L11 · 4대 권역 분산 허브 플로우</option>
        <option value="cases_table">L12 · 네이티브 벤치마크 비교표</option>
        <option value="global_kr">L13 · 글로벌 vs 한국 + 3D 헤리티지 글로브</option>
        <option value="split_contrast">L14 · 기회 vs 제약 분할 보드</option>
        <option value="killcritic">L15 · 300-DPI 2×2 리스크 사분면 매트릭스</option>
        <option value="x10think">L16 · 3단계 인과 연쇄 플로우</option>
        <option value="timeline">L17 · 300-DPI S-커브 + 5단계 타임라인</option>
        <option value="alt3_matrix">L18 · ALT3 전략 + 의사결정 평가 매트릭스 표</option>
        <option value="roadmap_rfp">L19 · P0→P2 액션플랜 + RFP 방패</option>
        <option value="closing">L20 · ELI10 비유 & 최종 클로징</option>
      </select>

      <label class="lbl">✏️ 슬라이드 제목 (실시간 반영)</label>
      <input id="edTitle" class="inp" oninput="applyTextEdit()" />

      <label class="lbl">💡 핵심 결론 배너 (Action Assertion)</label>
      <textarea id="edKey" class="inp" oninput="applyTextEdit()"></textarea>

      <label class="lbl">📋 핵심 불릿 (줄바꿈 구분)</label>
      <textarea id="edBullets" class="inp" style="min-height:92px" oninput="applyTextEdit()"></textarea>

      <label class="lbl">🎙️ /zzcraft(ps) 발표자 노트 (Speaker Notes)</label>
      <textarea id="edNotes" class="inp" style="min-height:76px" oninput="applyTextEdit()"></textarea>
    </div>
  </section>

  <!-- RIGHT: /zzcraft(ps) 7-STAGE MASTER PREVIEW -->
  <section class="pane">
    <div class="pane-hd">
      <strong style="font-size:12.5px;color:#fcd34d">🏛️ 우측 · /zzcraft(ps) 7단계 장인 16:9 실시간 프리뷰</strong>
      <div style="display:flex;gap:6px">
        <button type="button" onclick="moveSlide(-1)">◀ 이전</button>
        <button type="button" onclick="moveSlide(1)">다음 ▶</button>
      </div>
    </div>
    <div class="pane-bd craft-stage">
      <section class="slide ch1" id="craftCanvas"></section>
      <div class="notes-box" id="craftNotes"></div>
    </div>
  </section>
</main>

<section id="printDeck"></section>

<script>
(function(){{
  "use strict";
  const PAYLOAD = {safe_json};
  const SLIDES = PAYLOAD.slides;
  {_SLIDE_RENDERER_JS}

  let idx = 0;
  function loadEditor() {{
    const sl = SLIDES[idx];
    document.getElementById('directIdxBadge').textContent = `S${{String(sl.no).padStart(2,'0')}} / 20`;
    document.getElementById('edKind').value = sl.kind;
    document.getElementById('edTitle').value = sl.title || '';
    document.getElementById('edKey').value = sl.keyMessage || '';
    document.getElementById('edBullets').value = (sl.bullets || []).join('\\n');
    document.getElementById('edNotes').value = sl.speakerNotes || '';
    document.getElementById('slideGrid').innerHTML = SLIDES.map((s,i) => `<button type="button" class="sbtn ${{i===idx?'active':''}}" onclick="selectSlide(${{i}})">S${{String(s.no).padStart(2,'0')}}</button>`).join('');
  }}

  window.selectSlide = function(i) {{ idx = i; loadEditor(); renderCraft(); }};
  window.moveSlide = function(d) {{ idx = Math.max(0, Math.min(SLIDES.length-1, idx+d)); loadEditor(); renderCraft(); }};
  window.setSplit = function(mode) {{
    const g = document.getElementById('dualGrid');
    g.className = 'dual-grid' + (mode==='left' ? ' only-left' : (mode==='right' ? ' only-right' : ''));
  }};
  window.applyKindChange = function() {{
    const sl = SLIDES[idx];
    const nk = document.getElementById('edKind').value;
    sl.kind = nk;
    if (nk === 'zone_radar') sl.chart_key = 'radar';
    else if (nk === 'zone_funnel') sl.chart_key = 'funnel';
    else if (nk === 'zone_curve') sl.chart_key = 'night_curve';
    else if (nk === 'killcritic') sl.chart_key = 'risk_quad';
    else if (nk === 'cases_table' && !sl.tableRows) sl.tableRows = SLIDES[11].tableRows;
    else if (nk === 'alt3_matrix' && !sl.matrixRows) sl.matrixRows = SLIDES[17].matrixRows;
    renderCraft();
  }};
  window.applyTextEdit = function() {{
    const sl = SLIDES[idx];
    sl.title = document.getElementById('edTitle').value;
    sl.keyMessage = document.getElementById('edKey').value;
    sl.bullets = document.getElementById('edBullets').value.split(/\\n+/).filter(Boolean);
    sl.speakerNotes = document.getElementById('edNotes').value;
    renderCraft();
  }};
  window.renderCraft = function() {{
    const sl = SLIDES[idx];
    const th = document.getElementById('edTheme').value;
    const c = document.getElementById('craftCanvas');
    c.className = 'slide ' + chClass(sl.no, th);
    c.innerHTML = buildSlideHTML(sl, PAYLOAD);
    document.getElementById('craftNotes').innerHTML = `<b style="color:#fcd34d">🎙️ 발표자 노트 (Slide ${{String(sl.no).padStart(2,'0')}} · ${{esc(sl.archetype)}})</b><br/>${{esc(sl.speakerNotes || sl.keyMessage)}}`;
  }};
  window.printAll20 = function() {{
    const th = document.getElementById('edTheme').value;
    document.getElementById('printDeck').innerHTML = SLIDES.map(sl => `<section class="slide ${{chClass(sl.no, th)}}">${{buildSlideHTML(sl, PAYLOAD)}}</section>`).join('');
    setTimeout(() => window.print(), 140);
  }};

  loadEditor();
  renderCraft();
}})();
</script>
</body>
</html>'''


def export_craft_pdf_slides(sources: List[Dict[str, Any]], topic: str, out_pdf: pathlib.Path) -> Dict[str, Any]:
    """Render 20-page 16:9 widescreen PDF Slide deck from the full-color HTML deck via Playwright msedge."""
    from playwright.sync_api import sync_playwright

    html_str = slide20.render_beautiful_web_deck_html(sources, topic)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_str)
        tmp_path = pathlib.Path(tf.name)
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(channel="msedge", headless=True)
            pg = br.new_page(viewport={"width": 1280, "height": 720})
            pg.goto(tmp_path.as_uri(), wait_until="networkidle")
            pg.wait_for_timeout(450)
            pg.pdf(
                path=str(out_pdf),
                width="13.333in",
                height="7.5in",
                print_background=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                prefer_css_page_size=True,
            )
            br.close()
    finally:
        try:
            tmp_path.unlink(missing_ok=True)
        except Exception:
            pass
    return {"path": str(out_pdf), "bytes": out_pdf.stat().st_size}


def export_craft_docx_handout(sources: List[Dict[str, Any]], topic: str, out_docx: pathlib.Path) -> Dict[str, Any]:
    """Generate 1:1 synchronized 20-slide Lecture Handout & Presenter Script (.docx, MIT python-docx)."""
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    plan = slide20.build_20_slides_plan(sources, topic)
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Malgun Gothic"
    style.font.size = Pt(10.5)

    # Cover Header
    h = doc.add_heading(f"{topic}", level=0)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sub = doc.add_paragraph()
    r = p_sub.add_run(
        f"ZZ SmartNotebook v3.5 · /zzcraft(ps) 20장 발표 교안 및 발표자 스크립트 유인물\n"
        f"생성일시: {plan['created_at']}  |  규격: 20장 풀컬러 · 15+ 비주얼 아키타입 · 7종 300-DPI 차트 · 2종 비교표"
    )
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Executive Summary KPI Table
    doc.add_heading("0. 핵심 실측 KPI 요약", level=1)
    kpis = plan["data"]["hero_kpis"][:4]
    tbl = doc.add_table(rows=1 + len(kpis), cols=3)
    tbl.style = "Light Grid Accent 1"
    for ci, lbl in enumerate(["핵심 지표", "실측 수치", "근거 및 맥락"]):
        tbl.rows[0].cells[ci].text = lbl
    for ri, k in enumerate(kpis, 1):
        tbl.rows[ri].cells[0].text = str(k["label"])
        tbl.rows[ri].cells[1].text = str(k["value"])
        tbl.rows[ri].cells[2].text = str(k["context"])

    doc.add_heading("1. 20장 슬라이드별 상세 교안 & 발표자 스크립트", level=1)
    for sl in plan["slides"]:
        doc.add_heading(f"Slide {sl['no']:02d} — {sl['title']}", level=2)
        meta_p = doc.add_paragraph()
        rm = meta_p.add_run(f"[아키타입] {sl['archetype']}   |   [시각 연출] {sl['visualCue']}")
        rm.bold = True
        rm.font.size = Pt(9.5)
        rm.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)

        key_p = doc.add_paragraph()
        rk = key_p.add_run(f"● 핵심 결론: {sl['keyMessage']}")
        rk.bold = True

        for b in sl["bullets"]:
            doc.add_paragraph(str(b), style="List Bullet")

        # Include structured table if slide has one
        trows = sl.get("tableRows") or sl.get("matrixRows")
        if trows:
            stbl = doc.add_table(rows=len(trows), cols=len(trows[0]))
            stbl.style = "Light Shading Accent 1"
            for r_i, row in enumerate(trows):
                for c_i, val in enumerate(row):
                    stbl.rows[r_i].cells[c_i].text = str(val)

        note_p = doc.add_paragraph()
        rn = note_p.add_run(f"🎙️ 발표자 스크립트: {sl.get('speakerNotes', '')}")
        rn.font.size = Pt(9.8)
        rn.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    out_docx.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_docx))
    return {"path": str(out_docx), "bytes": out_docx.stat().st_size, "slides": len(plan["slides"])}
