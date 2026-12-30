/* ZZ SmartBook 5-Module Suite — Shared Clean-Room Client Core (Zero-CDN) */
(function () {
  "use strict";

  const STORE_KEY = "zz_smartbook_suite_v35_state";
  const THIRD_PARTY_PATTERNS = [
    /무단\s*전재\s*(및|·)?\s*재배포\s*금지/i,
    /all\s+rights\s+reserved/i,
    /copyright\s*©?\s*\d{4}/i,
    /\bISBN[\s:-]*97[89][-\d]{10,}/i,
    /(연합뉴스|조선일보|중앙일보|동아일보|한겨레|경향신문|매일경제|한국경제|KBS|MBC|SBS|Reuters|Bloomberg)/i,
  ];
  const AI_CLICHES = ["혁신적인", "획기적인", "패러다임", "시너지", "게임체인저", "놀라운", "압도적인", "인사이트를 제공"];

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
    person: '<svg viewBox="0 0 20 24" fill="currentColor"><circle cx="10" cy="5.5" r="3.6"/><rect x="4.5" y="10.5" width="11" height="11" rx="4.5"/></svg>',
  };

  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }
  function picto(name, tone = "cyan", sz = "") {
    return `<span class="picto ${tone} ${sz}">${SVGS[name] || SVGS.spark}</span>`;
  }
  function toast(msg) {
    let el = document.getElementById("zzToast");
    if (!el) {
      el = document.createElement("div");
      el.id = "zzToast";
      el.className = "zz-toast";
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.style.display = "block";
    clearTimeout(window.__zzToastT);
    window.__zzToastT = setTimeout(() => { el.style.display = "none"; }, 3400);
  }
  function downloadText(filename, text, mime = "text/plain;charset=utf-8") {
    const blob = new Blob([text], { type: mime });
    downloadBlob(filename, blob);
  }
  function downloadBlob(filename, blob) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  }
  function humanize(s) {
    let t = String(s || "");
    const rep = { "혁신적인": "검증된", "획기적인": "실질적인", "패러다임": "구조", "시너지": "결합 효과", "게임체인저": "전환점", "놀라운": "주목할", "압도적인": "뚜렷한" };
    Object.keys(rep).forEach((k) => { t = t.split(k).join(rep[k]); });
    return t;
  }
  function auditCliches(s) {
    const hits = AI_CLICHES.filter((w) => String(s || "").includes(w));
    return { count: hits.length, hits };
  }

  function defaultState() {
    const seed = window.ZZ_SEED || {};
    return {
      topic: seed.topic || "전주 한옥마을과 K-컬처 지속가능 지역관광 전략",
      sources: seed.default_source ? [seed.default_source] : [],
      audit: [],
      usingSeed: true,
    };
  }
  function loadState() {
    try {
      const raw = localStorage.getItem(STORE_KEY);
      if (!raw) return defaultState();
      const parsed = JSON.parse(raw);
      if (!parsed.sources || !parsed.sources.length) return defaultState();
      return parsed;
    } catch (_) {
      return defaultState();
    }
  }
  function saveState(st) {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(st)); } catch (_) {}
  }

  function verifySelfAuthored(name, text, attested) {
    if (!attested) throw new Error("본인 직접 생성 자료 확인 체크박스에 동의해야 투입할 수 있습니다.");
    const head = (text || "").slice(0, 6000);
    for (const pat of THIRD_PARTY_PATTERNS) {
      if (pat.test(head)) {
        throw new Error(`타인 저작물·언론사·ISBN 저작권 표식이 감지되어 차단되었습니다 (${name}). 본인 작성 자료만 올려주세요.`);
      }
    }
    return "SELF_ATTESTED";
  }

  function getActiveSources(st) {
    return (st.sources || []).filter((s) => s.enabled !== false && (s.text || "").trim().length > 10);
  }

  function extractLivePack(st) {
    const seed = window.ZZ_SEED || {};
    const active = getActiveSources(st);
    const isSeedOnly = active.length === 1 && active[0].id === "seed_jeonju_hanok" && st.topic === seed.topic;
    if (isSeedOnly && seed.infog_data && seed.slides) {
      return {
        topic: st.topic,
        infog: seed.infog_data,
        slides: JSON.parse(JSON.stringify(seed.slides)),
        mcp_prompt: seed.mcp_prompt,
        mindmap_svg: seed.mindmap_svg,
        docs: seed.docs,
        flashcards: seed.flashcards,
        quiz: seed.quiz,
        podcast10: JSON.parse(JSON.stringify(seed.podcast_script_10m || [])),
        voicegroup: seed.voicegroup || [],
      };
    }

    // Dynamic client-side rebuild when user uploads their own new reports!
    const topic = st.topic || (active[0] ? active[0].name.replace(/\.[^.]+$/, "") : "ZZ SmartBook 노트북");
    const merged = active.map((s) => s.text).join("\n\n");
    const sents = merged
      .replace(/[#*`>|]+/g, " ")
      .split(/(?<=[\.\!\?다요])\s+|\n+/)
      .map((x) => humanize(x.replace(/\s+/g, " ").trim()))
      .filter((x) => x.length >= 26 && x.length <= 180);
    const pick = (i) => (sents.length ? sents[i % sents.length] : `${topic}의 핵심 정량 근거와 현장 실행 방안을 정리했습니다.`);

    const pcts = [];
    const pctRe = /([가-힣A-Za-z0-9\s]{2,14})[^\d%]{0,8}(\d{1,3}(?:\.\d+)?)\s*%/g;
    let m;
    while ((m = pctRe.exec(merged)) && pcts.length < 4) {
      const v = parseFloat(m[2]);
      if (v > 0 && v <= 100) pcts.push({ label: m[1].trim().slice(-10) || `지표 ${pcts.length + 1}`, value: v });
    }
    const baseInfog = JSON.parse(JSON.stringify(seed.infog_data || {}));
    baseInfog.topic = topic;
    baseInfog.deck = pick(0).slice(0, 110);
    if (pcts.length >= 2) baseInfog.pct_bars = pcts;
    baseInfog.contrast_left = [pick(1), pick(2), pick(3)];
    baseInfog.contrast_right = [pick(4), pick(5), pick(6)];

    const slides = JSON.parse(JSON.stringify(seed.slides || []));
    if (slides.length) {
      slides[0].title = topic;
      slides[0].keyMessage = baseInfog.deck;
      slides.forEach((sl, idx) => {
        if (idx > 0 && idx < 19 && sents.length > 4) {
          sl.keyMessage = pick(idx * 2).slice(0, 92);
          sl.bullets = [pick(idx * 2 + 1).slice(0, 88), pick(idx * 2 + 2).slice(0, 88), pick(idx * 2 + 3).slice(0, 88)];
        }
      });
    }

    const turns = [];
    const chapters = ["01. 핵심 결론", "02. 실측 수치", "03. 현장 메커니즘", "04. KILLCRITIC 감사", "05. ALT3 전략 & 실행"];
    for (let i = 0; i < 20; i++) {
      const isA = i % 2 === 0;
      turns.push({
        speaker: isA ? "공학 해설 여자 아나운서" : "공학 해설 남자 아나운서",
        role: isA ? "진행 앵커" : "심층 해설",
        chapter: chapters[Math.floor(i / 4) % chapters.length],
        text: isA
          ? `지금 보시는 '${topic}' 원문에서 주목할 대목이 있습니다. ${pick(i * 2)}`
          : `정확히 짚으셨습니다. 현장 데이터 관점에서 보완하면 ${pick(i * 2 + 1)}`,
      });
    }

    return {
      topic,
      infog: baseInfog,
      slides,
      mcp_prompt: `# Beautiful.ai MCP 20-Slide Prompt — ${topic}\n\n` + slides.map((s) => `### Slide ${String(s.no).padStart(2, "0")}: ${s.title}\n- ${s.keyMessage}\n` + s.bullets.map((b) => `  - ${b}`).join("\n")).join("\n\n"),
      mindmap_svg: seed.mindmap_svg || "",
      docs: {
        briefing_md: `# ${topic} — 핵심 브리핑\n\n## 결론\n${baseInfog.deck}\n\n## 핵심 근거\n` + sents.slice(0, 8).map((x) => `- ${x}`).join("\n"),
        study_guide_md: `# ${topic} — 학습 가이드\n\n` + sents.slice(0, 6).map((x, i) => `### 핵심 개념 ${i + 1}\n${x}\n`).join("\n"),
        timeline_md: `# ${topic} — 로드맵 타임라인\n\n- P0 (2주): $0 선검증 파일럿\n- P1 (1분기): 현장 TCO·지표 실측\n- P2 (연간): 표준 확산 정착`,
        faq_md: `# ${topic} — 핵심 FAQ\n\n**Q1. 핵심 결론은?**\nA. ${pick(0)}\n\n**Q2. 가장 먼저 점검할 리스크는?**\nA. ${pick(4)}`,
      },
      flashcards: sents.slice(0, 6).map((x, i) => ({ tag: `핵심 ${i + 1}`, front: `'${topic}' 핵심 포인트 #${i + 1}의 원문 근거는?`, back: x })),
      quiz: [
        { no: 1, question: `'${topic}'에서 최우선으로 검증해야 할 기준은?`, options: ["감이나 홍보 문구 중심 투자", "실측 KPI·지속 운영비(TCO)·현장 수용성", "단발성 일회 행사", "외부 유료 API 종속"], answer_index: 1, explanation: "원문은 정량 KPI와 TCO 가드레일 검증을 핵심으로 제시합니다." },
        { no: 2, question: "P0 초기 2주 파일럿 단계의 핵심 목적은?", options: ["대규모 설비 선투자", "$0 오픈소스 기반 가설 검증 및 기준선 고정", "장기 홍보 캠페인", "외부 저작물 수집"], answer_index: 1, explanation: "2주 $0 소규모 파일럿으로 리스크를 선제 차단합니다." },
      ],
      podcast10: turns,
      voicegroup: seed.voicegroup || [],
    };
  }

  function answerQuestion(query, codes, st) {
    const active = getActiveSources(st);
    const merged = active.map((s) => ({ name: s.name, sents: s.text.replace(/[#*`>|]+/g, " ").split(/(?<=[\.\!\?다요])\s+|\n+/).map((x) => x.trim()).filter((x) => x.length >= 20) }));
    const qTerms = (query || "").toLowerCase().split(/[\s,?!.]+/).filter((w) => w.length >= 2);
    const scored = [];
    merged.forEach((src) => {
      src.sents.forEach((sent) => {
        const low = sent.toLowerCase();
        let sc = 0;
        qTerms.forEach((w) => { if (low.includes(w)) sc += 3; });
        if (/\d/.test(sent)) sc += 1;
        if (sc > 0) scored.push({ sc, sent: humanize(sent), src: src.name });
      });
    });
    scored.sort((a, b) => b.sc - a.sc);
    const top = scored.slice(0, 4);
    const fallback = active.length ? humanize(active[0].text.slice(0, 260)) : "먼저 좌측에서 본인 자료를 투입해 주세요.";
    const lines = [];
    lines.push(`### 결론 (${codes.join(" · ") || "/HUMAN"})`);
    lines.push(top.length ? top[0].sent : fallback);
    if (top.length > 1) {
      lines.push("\n### 원문 실측 근거");
      top.slice(1).forEach((t, i) => lines.push(`- [S${i + 1}] ${t.sent}`));
    }
    if (codes.includes("KILLCRITIC")) {
      lines.push("\n### KILLCRITIC 병목·리스크 감사");
      lines.push("- 초기 홍보·기대치 과열보다 지속 운영비(TCO)와 현장 수용성 병목을 먼저 검증해야 합니다.");
      lines.push("- 본예산 집행 전 2주 $0 소규모 파일럿 통과를 의무 조건으로 고정하세요.");
    }
    if (codes.includes("X10THINK")) {
      lines.push("\n### X10THINK 전제 → 원인 → 파급");
      lines.push("- 숨은 전제: 인프라 구축만으로 체류와 재방문이 자동 보장되지 않습니다.\n- 2차 파급: 데이터 표준과 운영 역량을 확보한 주체가 2027~2030년 생태계를 주도합니다.");
    }
    if (codes.includes("ALT3")) {
      lines.push("\n### ALT3 3대 실행 대안");
      lines.push("- **A안 (선검증형)**: $0 오픈소스 2주 파일럿 집중\n- **B안 (하이브리드 추천)**: 85% $0 자동화 + 15% 핵심 과제 집중\n- **C안 (플랫폼 주도)**: 컨소시엄 기반 전면 표준 구축");
    }
    if (codes.includes("ELI10")) {
      lines.push("\n### ELI10 10살도 이해하는 비유");
      lines.push(`- '${st.topic}'은 큰 시장에서 '진짜 사람들이 오래 머물고 다시 찾는 길'만 짚어주는 정밀 나침반과 같습니다.`);
    }
    const md = humanize(lines.join("\n"));
    return { answer_md: md, citations: top.map((t, i) => ({ sid: `S${i + 1}`, name: t.src })), audit: auditCliches(md) };
  }

  async function detectLocalBridge() {
    if (location.protocol === "https:") return false;
    try {
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), 900);
      const r = await fetch("http://127.0.0.1:8791/api/health", { signal: ctrl.signal });
      clearTimeout(t);
      return r.ok;
    } catch (_) {
      return false;
    }
  }

  function mountHeader(activeKey, onTopicChange) {
    const st = loadState();
    const modules = [
      { key: "audio", label: "🎙️ /zzsmartbook(audio)", href: "/zzsmartbook(audio)" },
      { key: "video", label: "🎬 /zzsmartbook(video)", href: "/zzsmartbook(video)" },
      { key: "info", label: "📊 /zzsmartbook(info)", href: "/zzsmartbook(info)" },
      { key: "ps", label: "📽️ /zzsmartbook(ps)", href: "/zzsmartbook(ps)" },
      { key: "mds", label: "📝 /zzsmartbook(mds)", href: "/zzsmartbook(mds)" },
    ];
    const hdr = document.getElementById("zzHeader");
    if (!hdr) return;
    hdr.className = "zz-topbar";
    hdr.innerHTML = `
      <a class="zz-brand" href="/zzsmartbook" title="/zzsmartbook 시작페이지로 이동">
        <div class="zz-orb">ZZ</div>
        <div>
          <span class="zz-brand-title">ZZ SmartBook Suite</span>
          <span class="zz-brand-sub">5대 모듈 Vercel 클라우드 · $0 무제한</span>
        </div>
      </a>
      <nav class="zz-mod-nav">
        ${modules.map((m) => `<a class="zz-mod-link ${m.key === activeKey ? "active" : ""}" href="${m.href}">${m.label}</a>`).join("")}
      </nav>
      <input id="zzTopicInput" class="zz-topic-inp" value="${esc(st.topic)}" placeholder="노트북 주제" />
      <span id="zzBridgePill" class="pill cyan">☁️ Vercel 클라우드 모드</span>
    `;
    const inp = document.getElementById("zzTopicInput");
    inp.addEventListener("change", () => {
      const cur = loadState();
      cur.topic = inp.value.trim() || cur.topic;
      saveState(cur);
      if (onTopicChange) onTopicChange(cur);
      toast("주제가 5대 스튜디오 전체에 동기화되었습니다.");
    });
    detectLocalBridge().then((ok) => {
      const p = document.getElementById("zzBridgePill");
      if (ok && p) {
        p.className = "pill ok";
        p.textContent = "⚡ 로컬 8791 GPU/PPTX 브릿지 연결됨";
        window.ZZ_LOCAL_BRIDGE = true;
      }
    });
  }

  function mountSourceSidebar(containerId, onChange) {
    const el = document.getElementById(containerId);
    if (!el) return;
    function render() {
      const st = loadState();
      el.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:9px">
          <strong style="font-size:13px">🛡️ 본인 자료 전용 허브</strong>
          <button class="btn btn-sm" id="zzResetSeedBtn">기본 샘플 복원</button>
        </div>
        <div class="guard-box">
          <label style="display:flex;gap:7px;align-items:flex-start;cursor:pointer;color:#a7f3d0;font-weight:700">
            <input id="zzAttestCb" type="checkbox" checked style="margin-top:2px" />
            <span>본인 직접 생성 자료만 투입 (언론기사·ISBN·타인 저작물 자동 차단 · 5대 모듈 공유)</span>
          </label>
        </div>
        <div id="zzGuardAlert" class="guard-alert"></div>
        <div id="zzDropzone" class="dropzone">
          <strong>📁 본인 생성 파일 업로드</strong>
          <p style="margin:3px 0 0;font-size:11px;color:var(--muted)">.md · .txt · .json · .html · .csv (브라우저 즉시 분석)</p>
          <input id="zzFileInp" type="file" multiple accept=".md,.txt,.json,.html,.htm,.csv" style="display:none" />
        </div>
        <details style="margin-bottom:10px;background:rgba(9,14,28,0.75);border:1px solid var(--hairline);border-radius:10px;padding:7px 9px">
          <summary style="cursor:pointer;font-size:11.3px;font-weight:700;color:#67e8f9">✍️ 본인 작성 텍스트 직접 추가</summary>
          <div style="margin-top:7px;display:flex;flex-direction:column;gap:6px">
            <input id="zzTxtTitle" class="inp" placeholder="자료 제목" />
            <textarea id="zzTxtBody" class="inp" placeholder="본인이 작성한 리포트/메모 본문..."></textarea>
            <button class="btn btn-sm btn-emerald" id="zzAddTxtBtn">+ 텍스트 투입</button>
          </div>
        </details>
        <div style="font-size:11px;color:var(--muted);margin-bottom:6px">투입된 본인 자료 (${st.sources.length}종 · 5개 모듈 실시간 공유)</div>
        ${st.sources.map((s) => `
          <div class="src-card ${s.enabled === false ? "off" : ""}">
            <input type="checkbox" ${s.enabled !== false ? "checked" : ""} data-tog="${esc(s.id)}" style="margin-top:3px;cursor:pointer"/>
            <div style="flex:1;min-width:0">
              <div class="src-title" title="${esc(s.name)}">${esc(s.name)}</div>
              <div class="src-meta"><span class="pill ok" style="padding:1px 6px;font-size:9.5px">🛡️ 본인인증</span><span>${Number(s.chars || (s.text || "").length).toLocaleString()}자</span></div>
            </div>
            <button class="btn btn-sm btn-danger" data-del="${esc(s.id)}" style="padding:2px 6px">✕</button>
          </div>
        `).join("")}
      `;
      const showAlert = (msg) => {
        const a = document.getElementById("zzGuardAlert");
        a.style.display = msg ? "block" : "none";
        a.innerHTML = msg ? `<b>🚫 업로드 차단 (저작권 보호 가드)</b><br/>${esc(msg)}` : "";
      };
      const dz = document.getElementById("zzDropzone");
      const fi = document.getElementById("zzFileInp");
      dz.onclick = () => fi.click();
      dz.ondragover = (e) => { e.preventDefault(); dz.classList.add("drag"); };
      dz.ondragleave = () => dz.classList.remove("drag");
      const handleFiles = async (files) => {
        showAlert("");
        const cur = loadState();
        const att = document.getElementById("zzAttestCb").checked;
        let ok = 0;
        for (const f of files) {
          const txt = await f.text();
          try {
            verifySelfAuthored(f.name, txt, att);
            cur.sources.unshift({ id: "src_" + Date.now() + "_" + Math.random().toString(36).slice(2, 6), name: f.name, origin: "Upload", provenance: "SELF_ATTESTED", enabled: true, chars: txt.length, text: txt.slice(0, 60000) });
            cur.topic = f.name.replace(/\.[^.]+$/, "").replace(/_/g, " ");
            ok++;
          } catch (err) {
            showAlert(err.message);
          }
        }
        if (ok) {
          saveState(cur);
          const ti = document.getElementById("zzTopicInput");
          if (ti) ti.value = cur.topic;
          toast(`본인 자료 ${ok}종 투입 완료 — 5대 스튜디오 전체 반영됨!`);
          render();
          if (onChange) onChange(cur);
        }
      };
      dz.ondrop = (e) => { e.preventDefault(); dz.classList.remove("drag"); if (e.dataTransfer.files.length) handleFiles(e.dataTransfer.files); };
      fi.onchange = (e) => { if (e.target.files.length) handleFiles(e.target.files); fi.value = ""; };

      document.getElementById("zzAddTxtBtn").onclick = () => {
        showAlert("");
        const title = document.getElementById("zzTxtTitle").value.trim() || "본인 작성 메모";
        const body = document.getElementById("zzTxtBody").value.trim();
        if (body.length < 15) return toast("본문을 15자 이상 입력해 주세요.");
        try {
          verifySelfAuthored(title, body, document.getElementById("zzAttestCb").checked);
          const cur = loadState();
          cur.sources.unshift({ id: "txt_" + Date.now(), name: title, origin: "Text", provenance: "SELF_ATTESTED", enabled: true, chars: body.length, text: body });
          cur.topic = title;
          saveState(cur);
          const ti = document.getElementById("zzTopicInput");
          if (ti) ti.value = cur.topic;
          render();
          if (onChange) onChange(cur);
          toast("본인 텍스트가 5대 스튜디오 전체에 반영되었습니다!");
        } catch (err) { showAlert(err.message); }
      };
      document.getElementById("zzResetSeedBtn").onclick = () => {
        const d = defaultState();
        saveState(d);
        const ti = document.getElementById("zzTopicInput");
        if (ti) ti.value = d.topic;
        render();
        if (onChange) onChange(d);
        toast("전주 한옥마을 기본 샘플 데이터로 복원했습니다.");
      };
      el.querySelectorAll("[data-tog]").forEach((cb) => {
        cb.onchange = () => {
          const cur = loadState();
          const f = cur.sources.find((x) => x.id === cb.dataset.tog);
          if (f) f.enabled = cb.checked;
          saveState(cur);
          render();
          if (onChange) onChange(cur);
        };
      });
      el.querySelectorAll("[data-del]").forEach((btn) => {
        btn.onclick = () => {
          const cur = loadState();
          cur.sources = cur.sources.filter((x) => x.id !== btn.dataset.del);
          saveState(cur);
          render();
          if (onChange) onChange(cur);
        };
      });
    }
    render();
  }

  function mountFooter() {
    const f = document.getElementById("zzFooter");
    if (!f) return;
    f.className = "zz-footer";
    f.innerHTML = `
      <span>🛡️ <b>독립 오픈소스 Clean-Room 프로젝트</b> (Google·NotebookLM 무관) · 5대 전용 모듈 (/zzsmartbook(audio·video·info·ps·mds)) · 외부 CDN 0건</span>
      <span>⚖️ <b>본인 생성 자료 전용 보호 가드 ON</b> · 100% $0 무제한</span>
    `;
  }

  window.ZZ = {
    SVGS, esc, picto, toast, downloadText, downloadBlob, humanize, auditCliches,
    loadState, saveState, getActiveSources, extractLivePack, answerQuestion,
    mountHeader, mountSourceSidebar, mountFooter,
  };
})();
