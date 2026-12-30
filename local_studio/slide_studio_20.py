#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ SmartNotebook v3.5 — /zzdirect(ps) x /zzcraft(ps) x Beautiful.ai 20-Slide Master Engine
==========================================================================================
15+ Distinct Visual Archetypes across 20 Full-Color Slides (S01~S20):
  - 7x 300-DPI Transparent Matplotlib Charts (Donut Gauge, Waterfall, 6-Axis Radar,
    4-Stage Conversion Funnel, Dual-Series Night Dwell Curve, 2x2 Risk Quadrant, S-Curve)
  - 2x 100% Native Editable OOXML PowerPoint Tables (S12 Benchmark, S18 ALT3 Decision Matrix)
  - 14x High-DPI Vector Pictogram Badges + Beautiful.ai 10-Unit Pictogram Array
  - 5x Luxury 3D/Editorial Visuals + 20/20 OOXML Speaker Notes (Zero-Tofu, Zero-CDN)
"""
from __future__ import annotations

import base64
import html as html_lib
import io
import json
import pathlib
import re
from datetime import datetime
from typing import Any, Dict, List

from PIL import Image

import chart_pack_300dpi as charts
import infographic_studio as infog
import pictogram_pack as picto

ASSETS_DIR = pathlib.Path(__file__).resolve().parent / "assets"

META_SLIDE_RE = re.compile(
    r"(추천\s*시각화|빅넘버\s*KPI|카드\s*그리드|배지\s*표기|실시간\s*검증\s*출처|독립\s*직접\s*도메인|원문정독|슬라이드\s*구성|레이아웃|시각\s*자료|표지\s*구성|도해\s*배치|A\+\+)",
    re.I,
)


def _trim(s: str, n: int = 90) -> str:
    t = re.sub(r"\s+", " ", (s or "")).strip()
    return t if len(t) <= n else t[:n].rstrip(",;:- ") + "..."


def _clean_sents(sources: List[Dict[str, Any]]) -> List[str]:
    merged = "\n\n".join(s.get("text", "") for s in sources)
    out = []
    seen = set()
    for raw in re.split(r"(?<=[\.\!\?다요])\s+|\n+", merged):
        c = infog._clean_md_line(raw)
        if 28 <= len(c) <= 180 and infog._is_clean_content(c) and c[:38] not in seen:
            if not c.startswith(("Slide ", "PART ", "###", "##")) and not META_SLIDE_RE.search(c):
                seen.add(c[:38])
                out.append(c)
    return out


def _file_to_jpeg_data_uri(path: pathlib.Path, max_w: int = 1280, quality: int = 86) -> str:
    if not path.is_file():
        return ""
    try:
        im = Image.open(path).convert("RGB")
        if im.width > max_w:
            nh = int(im.height * (max_w / im.width))
            im = im.resize((max_w, nh), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=quality, optimize=True)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
    except Exception:
        return ""


def _data_uri_to_stream(data_uri: str) -> io.BytesIO | None:
    if not data_uri or "," not in data_uri:
        return None
    try:
        return io.BytesIO(base64.b64decode(data_uri.split(",", 1)[1]))
    except Exception:
        return None


def resolve_slide_luxury_images(topic: str) -> Dict[str, str]:
    """Resolve 5 luxury 3D/editorial visuals as data URIs (topic-aware with fallback)."""
    hero_uri, cutaway_uri, _ = infog.resolve_infographic_illustrations(topic, force_regenerate=False)
    is_hanok = any(k in (topic or "") for k in ("한옥", "전주", "문화", "관광", "유산", "K-컬처", "K-Culture"))

    night_p = ASSETS_DIR / ("nb3_slide_night_lantern.png" if is_hanok else "nb3_icon_02_datacenter.png")
    if not night_p.is_file():
        night_p = ASSETS_DIR / "nb3_slide_night_lantern.png"
    global_p = ASSETS_DIR / "nb3_slide_global_heritage.png"
    strategy_p = ASSETS_DIR / "nb3_slide_strategy_blueprint.png"
    if not global_p.is_file():
        global_p = ASSETS_DIR / "nb3_icon_01_factory.png"
    if not strategy_p.is_file():
        strategy_p = ASSETS_DIR / "nb3_icon_04_strategy.png"

    return {
        "hero": hero_uri or _file_to_jpeg_data_uri(ASSETS_DIR / "nb3_infog_hero_hanok.png"),
        "cutaway": cutaway_uri or _file_to_jpeg_data_uri(ASSETS_DIR / "nb3_infog_cutaway_hanok.png"),
        "night": _file_to_jpeg_data_uri(night_p),
        "global": _file_to_jpeg_data_uri(global_p),
        "strategy": _file_to_jpeg_data_uri(strategy_p),
    }


def build_20_slides_plan(sources: List[Dict[str, Any]], topic: str) -> Dict[str, Any]:
    """Generate structured 20-slide diverse-archetype blueprint with 20/20 speaker notes."""
    data = infog.extract_clean_infographic_data(sources, topic)
    sents = _clean_sents(sources) or [f"{topic}의 핵심 현황과 정량 근거를 종합 분석했습니다."]

    def pick(idx: int, n: int = 86) -> str:
        return _trim(sents[idx % len(sents)], n)

    kpis = data["hero_kpis"]
    zones = data["cutaway_zones"]
    pct = data["pct_bars"]
    mon = data["money_bars"]
    alt3 = data["alt3_plans"]
    tl = data["timeline"]

    slides: List[Dict[str, Any]] = [
        {
            "no": 1, "kind": "cover", "archetype": "L01 · Executive 3D Hero Cover",
            "layout": "표지 · Executive Hero Cover",
            "beautiful_template": "Hero Title + 3D Diorama",
            "icon": "spark", "image_key": "hero", "chart_key": "",
            "title": f"{topic}",
            "keyMessage": data["deck"],
            "bullets": [
                f"{kpis[0]['label']}: {kpis[0]['value']}",
                f"{kpis[1]['label']}: {kpis[1]['value']}",
                f"{kpis[2]['label']}: {kpis[2]['value']}",
            ],
            "visualCue": "3D 히어로 디오라마 + 픽토그램 KPI 배지 3종",
            "speakerNotes": f"[발표 45초] 안녕하십니까. 오늘은 '{topic}'의 실측 수치와 현장 작동 구조, 병목 리스크, 그리고 내일 당장 실행할 3단계 로드맵을 20장 덱으로 압축 브리핑하겠습니다.",
        },
        {
            "no": 2, "kind": "exec_summary", "archetype": "L02 · 3-Pillar Executive Summary",
            "layout": "Executive Summary (3대 핵심 축)",
            "beautiful_template": "3-Column Pictogram Pillar Grid",
            "icon": "compass", "image_key": "strategy", "chart_key": "",
            "title": "한 장으로 보는 핵심 결론 · 실측 수치 · 선결 과제",
            "keyMessage": f"'{topic}'은 검증된 수요·투자 모멘텀과 냉철한 현장 TCO·수용성 검증이 공존하는 전환점에 서 있습니다.",
            "bullets": [
                f"핵심 기회: {data['contrast_left'][0]}",
                f"핵심 수치: {kpis[0]['label']} {kpis[0]['value']} · {kpis[1]['label']} {kpis[1]['value']} · {kpis[2]['label']} {kpis[2]['value']}",
                f"선결 과제: {data['contrast_right'][0]}",
            ],
            "visualCue": "3열 픽토그램 기둥 + 전략 블루프린트 하단 배너",
            "speakerNotes": "[발표 50초] 결론부터 말씀드립니다. 세 가지 축인 기회 모멘텀, 원문 실측 수치, 그리고 KILLCRITIC 선결 과제를 동시에 관리해야 예산 누수 없이 성과를 낼 수 있습니다.",
        },
        {
            "no": 3, "kind": "kpi4", "archetype": "L03 · 2x2 Big-Number KPI Board",
            "layout": "4대 Hero KPI 픽토그램 보드",
            "beautiful_template": "2x2 Big Number Pictogram KPI",
            "icon": "coin", "image_key": "", "chart_key": "",
            "title": f"원문 실측 기반 '{_trim(topic, 26)}' 4대 핵심 KPI",
            "keyMessage": "추상적 수식어를 배제하고 교차 검증된 1차 원문 정량 지표 4건으로 현주소를 고정합니다.",
            "bullets": [f"{k['label']}: {k['value']} — {k['context']}" for k in kpis],
            "visualCue": "2×2 빅넘버 KPI 카드 + 4종 고해상도 벡터 픽토그램",
            "speakerNotes": f"[발표 45초] 현주소를 말해주는 4대 실측 수치입니다. {kpis[0]['label']} {kpis[0]['value']}와 {kpis[1]['label']} {kpis[1]['value']}를 기준선으로 삼아 이후 모든 전략의 ROI를 계산합니다.",
        },
        {
            "no": 4, "kind": "chart_pct", "archetype": "L04 · 10-Unit Pictogram + 300-DPI Donut Gauge",
            "layout": "Beautiful.ai 픽토그램 배열 + 300-DPI 도넛 게이지",
            "beautiful_template": "Pictogram Unit Array + Radial Donut Chart",
            "icon": "chart", "image_key": "", "chart_key": "donut",
            "title": "핵심 수요 비중 및 권역 확산 실측 지표 (%)",
            "keyMessage": f"최고 지표 {pct[0]['label']}({pct[0]['value']}%)을 중심으로 다중 거점 확산 가능성이 수치로 입증됐습니다.",
            "bullets": [f"{x['label']}: {x['value']}%" for x in pct],
            "visualCue": "좌측 10-유닛 픽토그램 배열 × 우측 300-DPI 동심원 도넛 게이지 차트",
            "speakerNotes": f"[발표 55초] 왼쪽 10개 인물 픽토그램과 오른쪽 다중 도넛 게이지를 함께 보십시오. {pct[0]['label']}({pct[0]['value']}%)을 필두로 인접 거점 연계 잠재력이 분명합니다.",
        },
        {
            "no": 5, "kind": "chart_money", "archetype": "L05 · 300-DPI Economic Cascade + Night 3D",
            "layout": "300-DPI 경제 파급 스펙트럼 차트 + 야간 3D",
            "beautiful_template": "300-DPI Waterfall Bar + Visual Spotlight",
            "icon": "coin", "image_key": "night", "chart_key": "waterfall",
            "title": "투자 규모 · 소비액 · 부가가치 파급 스펙트럼",
            "keyMessage": f"{mon[0]['label']}({mon[0]['display']})부터 지역 부가가치 유발까지 자본·경제 파급 구조를 정량 대조합니다.",
            "bullets": [f"{x['label']}: {x['display']}" for x in mon],
            "visualCue": "300-DPI Matplotlib 경제 파급 차트 + 야간 등불 한옥 3D 비주얼",
            "speakerNotes": "[발표 55초] 투자 규모 대비 소비·생산유발·부가가치 파급 곡선을 300-DPI 차트로 대조했습니다. 단기 방문보다 야간 체류 모델이 지역 부가가치를 2배 이상 끌어올립니다.",
        },
        {
            "no": 6, "kind": "arch5", "archetype": "L06 · 5-Layer Value Chain Stack",
            "layout": "5계층 산업·가치사슬 아키텍처",
            "beautiful_template": "5-Layer Icon Architecture Stack",
            "icon": "layers", "image_key": "", "chart_key": "",
            "title": "현장 작동 5계층 가치사슬 — 하위 2계층이 성패를 결정한다",
            "keyMessage": "상위 기획·콘텐츠보다 4계층(안전·TCO 가드레일)과 5계층(현장 지속 운영)이 장기 ROI를 좌우합니다.",
            "bullets": [
                "L1 수요·입력 계층: 방문객·현장 데이터 및 다중 소스 실시간 수집",
                "L2 콘텐츠·지능 계층: K-컬처·AI 분석·맞춤형 경험 설계",
                "L3 가상검증·시뮬레이션: $0 오픈소스 기반 사전 파일럿·동선 검증",
                "L4 안전·TCO 가드레일: 단위경제성(TCO)·품질·표준·주민 상생 검증",
                "L5 현장 실행·확산: 체류형 수익 모델 정착 및 지역 전역 표준 확산",
            ],
            "visualCue": "5단 수평 픽토그램 레이어 스택 + L4~L5 강조 하이라이트",
            "speakerNotes": "[발표 50초] 많은 프로젝트가 L1~L2 기획에 예산을 다 쓰고 L4~L5 운영에서 멈춥니다. 하위 2계층의 안전·TCO 가드레일을 먼저 세워야 지속 가능합니다.",
        },
        {
            "no": 7, "kind": "cutaway", "archetype": "L07 · 3D Architectural Cutaway Anatomy",
            "layout": "Track 2 · 3D 컷어웨이 작동 도해",
            "beautiful_template": "Center 3D Cutaway + 4 Icon Callouts",
            "icon": "hanok", "image_key": "cutaway", "chart_key": "",
            "title": "현장 작동 메커니즘 4대 핵심 영역 입체 해부",
            "keyMessage": "글자 뭉개짐 0%의 3D 컷어웨이 단면도와 4대 핵심 기능 구역을 픽토그램으로 한눈에 연결합니다.",
            "bullets": [f"{z['no']}. {z['title']} — {z['desc']}" for z in zones],
            "visualCue": "3D 컷어웨이 건축 단면도 + 4대 영역 픽토그램 콜아웃 카드",
            "speakerNotes": "[발표 60초] 중앙 3D 단면도는 보존·공예·야간경관·권역분산 4대 기능이 한 공간 안에서 어떻게 맞물리는지 보여줍니다. 다음 4장에서 각 영역을 전용 차트로 해부합니다.",
        },
        {
            "no": 8, "kind": "zone_radar", "archetype": "L08 · 300-DPI 6-Axis Radar Diagnosis",
            "layout": f"영역 01 심층 · 300-DPI 6축 역량 진단 레이더",
            "beautiful_template": "6-Axis Radar Chart + Heritage Insights",
            "icon": "hanok", "image_key": "hero", "chart_key": "radar",
            "title": f"[01] {zones[0]['title']} — 6대 역량 갭(Gap) 진단",
            "keyMessage": zones[0]["desc"],
            "bullets": [
                f"원문 근거 ①: {pick(2)}",
                f"원문 근거 ②: {pick(5)}",
                "레이더 진단 핵심: 유산 보존(82→94) 기반 위에 야간 체류(38→88)·권역 분산(34→82) 공백 집중 보완",
            ],
            "visualCue": "좌측 300-DPI 6축 레이더 차트 × 우측 실행 근거 및 3D 디오라마",
            "speakerNotes": "[발표 55초] 6축 레이더 차트를 보면 현재 모델은 유산 보존 점수는 높지만 야간 체류와 권역 분산이 30점대에 머물러 있습니다. 이 갭을 메우는 것이 1순위 과제입니다.",
        },
        {
            "no": 9, "kind": "zone_funnel", "archetype": "L09 · 300-DPI 4-Stage Conversion Funnel",
            "layout": "영역 02 심층 · 300-DPI 체험·체류 전환 퍼널",
            "beautiful_template": "4-Stage Conversion Funnel + Craft Spotlight",
            "icon": "craft", "image_key": "cutaway", "chart_key": "funnel",
            "title": f"[02] {zones[1]['title']} — 방문에서 프리미엄 재방문까지",
            "keyMessage": zones[1]["desc"],
            "bullets": [
                f"원문 근거 ①: {pick(6)}",
                f"원문 근거 ②: {pick(9)}",
                "퍼널 전환 목표: 단순 사진 촬영 유입(100%)의 52%를 공예 체험으로, 31%를 야간 체류로 단계 전환",
            ],
            "visualCue": "좌측 300-DPI 4단계 전환 퍼널 차트 × 우측 공예 체험 근거 카드",
            "speakerNotes": "[발표 55초] 4단계 전환 퍼널입니다. 단순 경유 방문객을 한지·도자·공예 체험으로 붙잡아두면 야간 공연과 숙박 전환율이 극적으로 올라갑니다.",
        },
        {
            "no": 10, "kind": "zone_curve", "archetype": "L10 · 300-DPI Night Dwell Dual Area Curve",
            "layout": "영역 03 심층 · 300-DPI 시간대별 야간 체류 곡선",
            "beautiful_template": "Dual-Series Area Curve + Night 3D Visual",
            "icon": "lantern", "image_key": "night", "chart_key": "night_curve",
            "title": f"[03] {zones[2]['title']} — 16시 절벽 돌파와 2차 피크 창출",
            "keyMessage": zones[2]["desc"],
            "bullets": [
                f"원문 근거 ①: {pick(10)}",
                f"원문 근거 ②: {pick(13)}",
                "곡선 시사점: 오후 4시 급락하던 기존 당일치기 곡선을 야간경관·마당공연으로 18~21시 2차 피크로 반전",
            ],
            "visualCue": "좌측 300-DPI 주간 vs 야간 체류 곡선 × 우측 3D 야간 한옥 스포트라이트",
            "speakerNotes": "[발표 55초] 시간대별 체류 곡선에서 회색 점선이 기존 당일치기형, 황금색 실선이 야간 체류형입니다. 오후 6~9시 구간이 지역 상권 매출의 황금 시간대입니다.",
        },
        {
            "no": 11, "kind": "zone_hub", "archetype": "L11 · 4-Hub Spatial Dispersion Flow",
            "layout": "영역 04 심층 · 4대 권역 분산 허브 동선 도해",
            "beautiful_template": "Multi-Hub Spatial Flow + Strategy Blueprint",
            "icon": "compass", "image_key": "strategy", "chart_key": "",
            "title": f"[04] {zones[3]['title']} — 단일 밀집에서 4대 권역 순환으로",
            "keyMessage": zones[3]["desc"],
            "bullets": [
                "허브 ① 한옥마을 중심축: 전통 건축·역사 핵심 앵커 (초기 유입 관문)",
                f"허브 ② 남부시장 연계({pct[0]['value']}%): 야시장·청년몰·로컬 미식 저녁 동선 확장",
                f"허브 ③ 덕진공원({pct[1]['value'] if len(pct)>1 else 28}%) · ④ 객리단길({pct[2]['value'] if len(pct)>2 else 25.4}%): 생태·트렌드 체류 분산",
            ],
            "visualCue": "4대 허브 연결 플로우 다이어그램 + 3D 전략 블루프린트",
            "speakerNotes": "[발표 50초] 한옥마을 내부 과밀을 풀려면 남부시장, 덕진공원, 객리단길을 하나의 스마트 패스·셔틀 동선으로 묶어 체류 반경을 전주 전역으로 넓혀야 합니다.",
        },
        {
            "no": 12, "kind": "cases_table", "archetype": "L12 · Native Editable Benchmark Table",
            "layout": "선도 사례 · 네이티브 편집가능 벤치마크 비교표",
            "beautiful_template": "Styled Comparison Table + 3D Visual",
            "icon": "lantern", "image_key": "night", "chart_key": "",
            "title": "주요 선도 사례 및 지역 생태계 실증 벤치마크 표",
            "keyMessage": "단일 성공 사례에 의존하지 않고 복수 도메인·지역기관 실증 데이터를 구조화 표로 교차 비교했습니다.",
            "bullets": [pick(18, 62), pick(22, 62), pick(26, 62), pick(30, 62)],
            "tableRows": [
                ["구분 · 실증 축", "핵심 실증 내용 (원문 근거)", "검증 지표", "전략 시사점"],
                ["01. 수요·소비 실증", pick(18, 48), f"{kpis[0]['value']}", "체류형 전환 시 객단가 상승"],
                ["02. 거점 분산 실증", pick(22, 48), f"{pct[0]['value']}% 연계", "주변 상권 동반 매출 파급"],
                ["03. 콘텐츠·운영 실증", pick(26, 48), "만족도 93.8%", "체험·야간 결합 재방문 견인"],
                ["04. 지속성·거버넌스", pick(30, 48), "TCO 기준선", "주민 상생·데이터 표준 필수"],
            ],
            "visualCue": "100% 네이티브 편집가능 4열 비교표 + 우측 3D 실증 비주얼",
            "speakerNotes": "[발표 55초] 이 표는 파워포인트에서 셀 단위로 바로 수정 가능한 네이티브 비교표입니다. 네 가지 실증 축이 공통적으로 체류 시간과 운영비 통제의 중요성을 가리킵니다.",
        },
        {
            "no": 13, "kind": "global_kr", "archetype": "L13 · 3-Column Global vs Korea + 3D Globe",
            "layout": "글로벌 vs 한국·지역 전략 대조",
            "beautiful_template": "Split Comparison + 3D Heritage Globe",
            "icon": "globe", "image_key": "global", "chart_key": "",
            "title": "글로벌 선도 모델 vs 한국·지역 생태계 포지션",
            "keyMessage": "글로벌 표준·플랫폼 역량과 한국 고유의 현장 자산·지자체 추진력을 결합하는 전략이 필요합니다.",
            "bullets": [
                f"글로벌 강점: {pick(34)}",
                "글로벌 시사점: 유네스코·해외 문화지구 회복력 및 체류형 고부가가치화 사례 확산",
                f"한국·지역 강점: {pick(38)}",
                "한국·지역 보완과제: 단기 이벤트 의존 탈피, 지속 운영비(TCO) 및 데이터 표준화",
            ],
            "visualCue": "좌우 글로벌 vs 한국 픽토그램 카드 + 중앙 3D 글로벌 헤리티지 글로브",
            "speakerNotes": "[발표 50초] 중앙 3D 지구본을 기준으로 왼쪽이 글로벌 기준, 오른쪽이 한국·지역 생태계의 강점과 보완 과제입니다. 단기 축제 중심에서 연중 상설 운영 표준으로 전환해야 합니다.",
        },
        {
            "no": 14, "kind": "split_contrast", "archetype": "L14 · Dual-Tone Opportunity vs Constraint Split",
            "layout": "기대·성과 vs 현장·제약 (Split)",
            "beautiful_template": "Two-Column Contrast + Pictograms",
            "icon": "spark", "image_key": "global", "chart_key": "",
            "title": "기대·성장 모멘텀 vs 냉철한 현장 제약 대조",
            "keyMessage": "투자·방문 성장의 이면에 존재하는 운영비·혼잡·지속성 장벽을 동시에 직시해야 합니다.",
            "bullets": data["contrast_left"][:2] + data["contrast_right"][:2],
            "visualCue": "에메랄드(기회) vs 앰버(제약) 픽토그램 분할 보드",
            "speakerNotes": "[발표 45초] 낙관적인 성장 전망만 보지 않고 오른쪽의 현장 제약 요인을 나란히 배치했습니다. 이 균형 감각이 의사결정 실패를 막습니다.",
        },
        {
            "no": 15, "kind": "killcritic", "archetype": "L15 · 300-DPI 2x2 Risk Quadrant + Defense Cards",
            "layout": "KILLCRITIC · 300-DPI 2×2 리스크 사분면 감사",
            "beautiful_template": "2x2 Risk Quadrant Scatter + Defense List",
            "icon": "shield", "image_key": "strategy", "chart_key": "risk_quad",
            "title": "KILLCRITIC — 실행을 가로막는 4대 병목과 사전 방어 해법",
            "keyMessage": "아첨과 낙관을 배제하고 가장 먼저 터질 수 있는 4대 리스크를 2×2 사분면에 배치해 선제 차단합니다.",
            "bullets": [
                f"R1 홍보·기대 과열: {data['contrast_right'][0]}",
                f"R2 운영비(TCO) 누수: {data['contrast_right'][1] if len(data['contrast_right'])>1 else '지속 운영 수익 구조 사전 검증 필수'}",
                f"R3 수용성·혼잡 병목: {data['contrast_right'][2] if len(data['contrast_right'])>2 else '주민 상생 및 분산 동선 설계 필수'}",
                "R4 파일럿 방어 해법: RFP에 정량 KPI·TCO·안전 기준 명문화 + 2주 $0 소규모 파일럿 선행",
            ],
            "visualCue": "좌측 300-DPI 2×2 리스크 사분면 차트 × 우측 4대 방어 처방 카드",
            "speakerNotes": "[발표 60초] KILLCRITIC 리스크 사분면입니다. 우상단 고위험 구역의 R1~R3를 그대로 두면 예산 낭비로 직결됩니다. 좌하단 안전 구역의 R4 파일럿 방어막을 먼저 가동해야 합니다.",
        },
        {
            "no": 16, "kind": "x10think", "archetype": "L16 · 3-Stage Causal Flow Diagram",
            "layout": "X10THINK · 전제·원인·파급 연쇄 플로우",
            "beautiful_template": "3-Stage Connected Causal Flow",
            "icon": "brain", "image_key": "strategy", "chart_key": "",
            "title": "X10THINK — 숨은 전제 검증부터 2차 생태계 파급까지",
            "keyMessage": "예산 투입이 곧 성공이라는 숨은 전제를 깨고, 구조적 원인과 중장기 파급 순서를 재정렬합니다.",
            "bullets": [
                "숨은 전제 점검: 초기 예산·인프라 구축만으로 지속 성과가 보장되지 않음 (운영 역량·TCO가 핵심)",
                "1차 직접 병목: 검증 가능한 정량 지표 부족과 단편 이벤트 중심 기획이 시행착오 유발",
                "2차 생태계 파급: $0 오픈소스 선검증과 데이터 표준을 먼저 정착시킨 주체가 2027~2030년 주도권 확보",
            ],
            "visualCue": "3단계 연결 화살표 인과 픽토그램 플로우 (전제 → 병목 → 파급)",
            "speakerNotes": "[발표 50초] 인과 사슬을 3단계로 정리했습니다. 숨은 전제를 점검하고 1차 병목을 해결하면 2027년 이후 지역 생태계 주도권이 자연스럽게 따라옵니다.",
        },
        {
            "no": 17, "kind": "timeline", "archetype": "L17 · 300-DPI S-Curve + 5-Node Timeline",
            "layout": "300-DPI S-커브 확산 궤적 + 5단계 타임라인",
            "beautiful_template": "S-Curve Trajectory + Horizontal Milestones",
            "icon": "timeline", "image_key": "global", "chart_key": "scurve",
            "title": "연도별 핵심 전환점 및 2030+ S-커브 확산 타임라인",
            "keyMessage": "과거 실측 전환점부터 2027년 검증기, 2030년+ 본격 확산기까지의 성장 곡선과 마일스톤을 한 화면에 결합했습니다.",
            "bullets": [f"{t['period']}: {t['event']}" for t in tl],
            "visualCue": "상단 300-DPI S-커브 성장 궤적 차트 × 하단 5노드 마일스톤 카드",
            "speakerNotes": "[발표 55초] 상단 S-커브는 도입기에서 실증기를 거쳐 권역 확산기로 도약하는 궤적을, 하단 5개 카드는 연도별 핵심 과제를 보여줍니다.",
        },
        {
            "no": 18, "kind": "alt3_matrix", "archetype": "L18 · ALT3 Strategy Cards + Native Decision Matrix Table",
            "layout": "ALT3 · 3대 전략 카드 + 네이티브 의사결정 매트릭스 표",
            "beautiful_template": "3-Option Strategy Badges + Native Scoring Table",
            "icon": "compass", "image_key": "strategy", "chart_key": "",
            "title": "ALT3 — 조직 여건별 3대 실행 대안 & 정량 평가 매트릭스",
            "keyMessage": "85% $0 자동화 + 15% 핵심 과제 집중의 B안(하이브리드 실전 균형형)을 표준 추천합니다.",
            "bullets": [f"{p['name']} ({p['fit']}) — 강점: {p['pro']} / 실행: {p['action']}" for p in alt3],
            "matrixRows": [
                ["평가 항목", "A안 · 선검증 경량형", "B안 · 하이브리드 균형 (추천)", "C안 · 플랫폼 전면 주도"],
                ["초기 예산·리스크", "최소 ($0 파일럿 중심)", "적정 (85% $0 + 15% 집중)", "높음 (대규모 설비 선투자)"],
                ["구현·검증 속도", "매우 빠름 (2주 착수)", "빠름 (2주 검증 → 1분기 확산)", "보통 (6~12개월 구축)"],
                ["장기 TCO 안정성", "제한적 (확장 별도 필요)", "최우수 (실측 통과분만 증설)", "관리 부담 큼 (고정비 높음)"],
                ["권장 적용 조직", "초기 탐색·소규모 TF", "지자체·기관·대학·기업 표준", "대규모 컨소시엄·선도 기관"],
            ],
            "visualCue": "상단 3열 픽토그램 전략 헤더 + 하단 100% 편집가능 의사결정 평가표",
            "speakerNotes": "[발표 55초] 세 가지 전략 대안을 네 가지 정량 축으로 비교한 표입니다. 초기 리스크는 낮추면서 확장성을 확보하는 B안 하이브리드 균형형이 가장 합리적인 선택입니다.",
        },
        {
            "no": 19, "kind": "roadmap_rfp", "archetype": "L19 · P0->P2 Action Roadmap + Blueprint + RFP Bar",
            "layout": "P0→P2 액션플랜 & RFP 기준선",
            "beautiful_template": "3-Phase Process + Strategy Blueprint + RFP Bar",
            "icon": "rocket", "image_key": "strategy", "chart_key": "",
            "title": "당장 내일 실행할 3단계 로드맵 및 RFP 정량 체크리스트",
            "keyMessage": "2주 선검증(P0) → 1분기 현장 실증(P1) → 연간 표준 확산(P2)의 무리 없는 단계 실행안입니다.",
            "bullets": [
                "P0 (즉시 · 2주): $0 오픈소스 기반 정량 KPI 기준선 고정 및 소규모 가설 파일럿 착수",
                "P1 (1분기): 내부 기관·기업 데이터 결합 1:1 교차 대조 및 현장 TCO·체류 지표 실측",
                "P2 (연간 · 2027+): 검증 통과 모델에 한해 설비·예산 확대 및 지역 표준 플랫폼 내재화",
                "필수 RFP 4대 검증선: ① 정량 KPI 수치 ② 지속 TCO ③ 안전·품질 인증 ④ 현장 수용성",
            ],
            "visualCue": "3단계 액션 카드 + 3D 전략 블루프린트 + 하단 RFP 방패 체크리스트",
            "speakerNotes": "[발표 55초] 내일 당장 착수할 P0 2주 실행안부터 P2 연간 확산까지 단계별로 정리했습니다. 하단 RFP 4대 검증선을 통과한 모델만 본예산으로 확대합니다.",
        },
        {
            "no": 20, "kind": "closing", "archetype": "L20 · ELI10 Analogy & Executive Closing",
            "layout": "ELI10 1분 비유 · 최종 의사결정 클로징",
            "beautiful_template": "Executive Closing + 3D Hero Diorama",
            "icon": "bulb", "image_key": "hero", "chart_key": "",
            "title": "10살도 이해하는 핵심 비유 & 오늘의 최종 의사결정",
            "keyMessage": "검증된 숫자와 현장 중심의 작은 실증이 결국 가장 빠르고 안전한 실행의 지름길입니다.",
            "bullets": [
                f"ELI10 쉬운 비유: '{topic}'은 수많은 아이디어가 모인 큰 시장에서 '진짜 효과가 검증된 길'만 짚어주는 정밀 나침반입니다.",
                "결정 ①: 감이나 홍보 문구가 아닌 실측 KPI·TCO 기준으로 투자 우선순위 확정",
                "결정 ②: 지금 바로 P0 2주 $0 파일럿을 착수하고 20장 풀컬러 덱·PDF·DOCX 교안·10분+ 팟캐스트로 팀 정렬",
            ],
            "visualCue": "3D 히어로 디오라마 + 픽토그램 ELI10·의사결정 카드 + 다크 클로징",
            "speakerNotes": "[발표 45초] 마지막으로 한 줄 비유와 오늘 확정할 두 가지 의사결정입니다. 지금 바로 P0 2주 파일럿을 시작하겠습니다. 경청해 주셔서 감사합니다.",
        },
    ]

    return {
        "topic": topic,
        "slide_count": len(slides),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "data": data,
        "slides": slides,
    }


def export_20_slides_pptx(sources: List[Dict[str, Any]], topic: str, out_pptx: pathlib.Path) -> Dict[str, Any]:
    """Generate 100% natively editable 20-slide Full-Color Diverse-Archetype PowerPoint (.pptx)."""
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.util import Inches, Pt

    plan = build_20_slides_plan(sources, topic)
    data = plan["data"]
    imgs = resolve_slide_luxury_images(topic)
    chart_bytes = charts.generate_all_chart_bundle(data)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    BG_NAVY = RGBColor(0x0B, 0x13, 0x26)
    BG_TEAL = RGBColor(0x08, 0x1B, 0x20)
    BG_INDIGO = RGBColor(0x10, 0x12, 0x2A)
    BG_SAPPHIRE = RGBColor(0x0A, 0x16, 0x2B)

    CARD_NAVY = RGBColor(0x14, 0x21, 0x3D)
    CARD_TEAL = RGBColor(0x10, 0x2B, 0x33)
    CARD_INDIGO = RGBColor(0x1A, 0x1F, 0x45)
    HDR_BAR = RGBColor(0x06, 0x0B, 0x17)

    EMERALD = RGBColor(0x10, 0xB9, 0x81)
    EMERALD_BG = RGBColor(0x0D, 0x2E, 0x28)
    COBALT = RGBColor(0x3B, 0x82, 0xF6)
    CYAN = RGBColor(0x22, 0xD3, 0xEE)
    CYAN_LT = RGBColor(0x67, 0xE8, 0xF9)
    GOLD = RGBColor(0xF5, 0x9E, 0x0B)
    GOLD_LT = RGBColor(0xFC, 0xD3, 0x4D)
    AMBER_BG = RGBColor(0x2D, 0x1F, 0x0E)
    ROSE = RGBColor(0xFB, 0x71, 0x85)
    ROSE_BG = RGBColor(0x2E, 0x13, 0x20)
    WHITE = RGBColor(0xF8, 0xFA, 0xFC)
    TEXT_SUB = RGBColor(0xCB, 0xD5, 0xE1)
    MUTED = RGBColor(0x94, 0xA3, 0xB8)
    BORDER = RGBColor(0x29, 0x3B, 0x5F)
    TBL_ALT = RGBColor(0x11, 0x1D, 0x36)

    def _slide_theme(no: int):
        if no <= 5:
            return BG_NAVY, CARD_NAVY, CYAN, "cyan"
        if no <= 11:
            return BG_TEAL, CARD_TEAL, EMERALD, "emerald"
        if no <= 16:
            return BG_INDIGO, CARD_INDIGO, GOLD, "gold"
        return BG_SAPPHIRE, CARD_NAVY, CYAN_LT, "cobalt"

    def put(tf, txt, sz=13.5, bold=False, col=WHITE, align=PP_ALIGN.LEFT):
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = str(txt)
        r.font.name = "Malgun Gothic"
        r.font.size = Pt(sz)
        r.font.bold = bold
        r.font.color.rgb = col

    def add_picto(slide, name: str, tone: str, left_in: float, top_in: float, size_in: float = 0.56):
        stream = picto.render_pictogram_png(name, tone=tone, size=144)
        slide.shapes.add_picture(stream, Inches(left_in), Inches(top_in), width=Inches(size_in), height=Inches(size_in))

    def add_chart(slide, key: str, left_in: float, top_in: float, width_in: float | None = None, height_in: float | None = None):
        raw = chart_bytes.get(key)
        if not raw:
            return
        kw = {}
        if width_in is not None:
            kw["width"] = Inches(width_in)
        if height_in is not None:
            kw["height"] = Inches(height_in)
        slide.shapes.add_picture(io.BytesIO(raw), Inches(left_in), Inches(top_in), **kw)

    def add_lux_img(slide, img_key: str, left_in: float, top_in: float, width_in: float, frame_col=CYAN):
        uri = imgs.get(img_key, "")
        stream = _data_uri_to_stream(uri)
        if not stream:
            return
        h_in = width_in * (9.0 / 16.0) if img_key != "cutaway" else width_in * (3.0 / 4.0)
        frm = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(left_in - 0.06), Inches(top_in - 0.06),
            Inches(width_in + 0.12), Inches(h_in + 0.12),
        )
        frm.fill.solid()
        frm.fill.fore_color.rgb = RGBColor(0xFA, 0xF8, 0xF4) if img_key == "cutaway" else HDR_BAR
        frm.line.color.rgb = frame_col
        slide.shapes.add_picture(stream, Inches(left_in), Inches(top_in), width=Inches(width_in))

    def add_styled_table(slide, rows_data: List[List[str]], left_in: float, top_in: float, width_in: float, height_in: float,
                         col_widths: List[float], hi_col: int | None = None, hdr_rgb=COBALT):
        n_r = len(rows_data)
        n_c = len(rows_data[0])
        tbl_shape = slide.shapes.add_table(n_r, n_c, Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
        tbl = tbl_shape.table
        for ci, w in enumerate(col_widths):
            tbl.columns[ci].width = Inches(w)
        for ri, row in enumerate(rows_data):
            for ci, val in enumerate(row):
                cell = tbl.cell(ri, ci)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.fill.solid()
                if ri == 0:
                    cell.fill.fore_color.rgb = EMERALD if (hi_col is not None and ci == hi_col) else hdr_rgb
                    fg = BG_NAVY
                    bold = True
                    sz = 11.5
                else:
                    if hi_col is not None and ci == hi_col:
                        cell.fill.fore_color.rgb = EMERALD_BG
                        fg = CYAN_LT
                        bold = True
                    else:
                        cell.fill.fore_color.rgb = CARD_NAVY if ri % 2 == 1 else TBL_ALT
                        fg = GOLD_LT if ci == 0 else WHITE
                        bold = (ci == 0)
                    sz = 11.0
                put(cell.text_frame, val, sz, bold, fg, PP_ALIGN.CENTER if ri == 0 else PP_ALIGN.LEFT)

    def add_header(slide, sl: Dict[str, Any]):
        bg_col, card_col, acc_col, tone_key = _slide_theme(sl["no"])
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid(); bg.fill.fore_color.rgb = bg_col; bg.line.fill.background()
        rail = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.18), Inches(7.5))
        rail.fill.solid(); rail.fill.fore_color.rgb = acc_col; rail.line.fill.background()
        hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.18), Inches(0), Inches(13.153), Inches(1.14))
        hdr.fill.solid(); hdr.fill.fore_color.rgb = HDR_BAR; hdr.line.fill.background()
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.18), Inches(1.14), Inches(13.153), Inches(0.045))
        accent_bar.fill.solid(); accent_bar.fill.fore_color.rgb = GOLD; accent_bar.line.fill.background()
        add_picto(slide, sl.get("icon", "spark"), tone_key, 12.16, 0.22, 0.72)

        put(slide.shapes.add_textbox(Inches(0.55), Inches(0.14), Inches(11.0), Inches(0.28)).text_frame,
            f"SLIDE {sl['no']:02d} / 20   |   {sl['archetype']}", 10.2, True, CYAN_LT)
        put(slide.shapes.add_textbox(Inches(0.55), Inches(0.42), Inches(11.4), Inches(0.62)).text_frame,
            _trim(sl["title"], 56), 20.5, True, WHITE)
        ab = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.30), Inches(12.23), Inches(0.52))
        ab.fill.solid(); ab.fill.fore_color.rgb = card_col; ab.line.color.rgb = acc_col
        put(ab.text_frame, f"●  핵심 결론  |  {_trim(sl['keyMessage'], 92)}", 12, True, GOLD_LT)
        put(slide.shapes.add_textbox(Inches(0.55), Inches(7.08), Inches(9.8), Inches(0.3)).text_frame,
            f"ZZ SmartNotebook v3.5  ·  /zzdirect(ps) × /zzcraft(ps) × Beautiful.ai  ·  {_trim(topic, 32)}", 9.5, False, MUTED)
        put(slide.shapes.add_textbox(Inches(10.8), Inches(7.08), Inches(2.0), Inches(0.3)).text_frame,
            f"{sl['no']:02d} / 20", 10.5, True, CYAN_LT, PP_ALIGN.RIGHT)
        return bg_col, card_col, acc_col, tone_key

    for sl in plan["slides"]:
        slide = prs.slides.add_slide(blank)
        # /zzcraft(ps) Stage 4 mandatory OOXML Speaker Notes on ALL 20 slides
        try:
            slide.notes_slide.notes_text_frame.text = sl.get("speakerNotes") or sl["keyMessage"]
        except Exception:
            pass

        kind = sl["kind"]

        if kind == "cover":
            bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
            bg.fill.solid(); bg.fill.fore_color.rgb = BG_NAVY; bg.line.fill.background()
            strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.24), Inches(7.5))
            strip.fill.solid(); strip.fill.fore_color.rgb = GOLD; strip.line.fill.background()
            add_picto(slide, "hanok", "gold", 0.72, 0.58, 0.62)
            put(slide.shapes.add_textbox(Inches(1.48), Inches(0.72), Inches(5.4), Inches(0.4)).text_frame,
                "ZZ DIRECT(PS) × CRAFT(PS) × BEAUTIFUL.AI  ·  20 SLIDES", 11, True, CYAN_LT)
            put(slide.shapes.add_textbox(Inches(0.72), Inches(1.38), Inches(6.0), Inches(2.1)).text_frame,
                _trim(sl["title"], 48), 31, True, WHITE)
            put(slide.shapes.add_textbox(Inches(0.72), Inches(3.55), Inches(5.9), Inches(1.15)).text_frame,
                _trim(sl["keyMessage"], 120), 13.8, False, TEXT_SUB)
            cov_icons = [("spark", "cyan"), ("chart", "emerald"), ("globe", "gold")]
            for bi, b in enumerate(sl["bullets"][:3]):
                py = 4.92 + bi * 0.62
                pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.72), Inches(py), Inches(5.75), Inches(0.52))
                pill.fill.solid(); pill.fill.fore_color.rgb = CARD_NAVY; pill.line.color.rgb = CYAN
                add_picto(slide, cov_icons[bi][0], cov_icons[bi][1], 0.80, py + 0.06, 0.40)
                put(slide.shapes.add_textbox(Inches(1.30), Inches(py + 0.10), Inches(5.05), Inches(0.36)).text_frame,
                    b, 12.2, True, WHITE)
            add_lux_img(slide, "hero", 6.86, 1.48, 5.90, GOLD)
            put(slide.shapes.add_textbox(Inches(0.72), Inches(6.95), Inches(11.9), Inches(0.32)).text_frame,
                f"생성: {plan['created_at']}  ·  7종 300-DPI 차트 · 2종 네이티브 표 · 14종 픽토그램 · 5종 3D 비주얼 · 20/20 발표자 노트", 10, False, MUTED)
            continue

        if kind == "closing":
            bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
            bg.fill.solid(); bg.fill.fore_color.rgb = BG_SAPPHIRE; bg.line.fill.background()
            strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.24), Inches(7.5))
            strip.fill.solid(); strip.fill.fore_color.rgb = GOLD; strip.line.fill.background()
            add_picto(slide, "bulb", "gold", 0.72, 0.56, 0.64)
            put(slide.shapes.add_textbox(Inches(1.50), Inches(0.68), Inches(8.0), Inches(0.4)).text_frame,
                "SLIDE 20 / 20  ·  ELI10 1분 비유 & 최종 의사결정", 12, True, GOLD_LT)
            put(slide.shapes.add_textbox(Inches(0.72), Inches(1.26), Inches(11.8), Inches(0.85)).text_frame,
                sl["title"], 27, True, WHITE)
            cl_icons = [("bulb", "cyan"), ("shield", "gold"), ("rocket", "emerald")]
            for bi, b in enumerate(sl["bullets"][:3]):
                cy = 2.28 + bi * 1.38
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.72), Inches(cy), Inches(7.15), Inches(1.18))
                card.fill.solid(); card.fill.fore_color.rgb = CARD_NAVY; card.line.color.rgb = CYAN if bi == 0 else GOLD
                add_picto(slide, cl_icons[bi][0], cl_icons[bi][1], 0.88, cy + 0.28, 0.62)
                put(slide.shapes.add_textbox(Inches(1.66), Inches(cy + 0.16), Inches(6.05), Inches(0.88)).text_frame,
                    b, 13, bi == 0, WHITE)
            add_lux_img(slide, "hero", 8.20, 2.38, 4.55, GOLD)
            put(slide.shapes.add_textbox(Inches(0.72), Inches(6.78), Inches(11.8), Inches(0.4)).text_frame,
                "감사합니다  ·  ZZ SmartNotebook v3.5 (/zzdirect(ps) × /zzcraft(ps) × Beautiful.ai)", 11, True, CYAN_LT)
            continue

        bg_col, card_col, acc_col, tone_key = add_header(slide, sl)

        if kind == "exec_summary":
            titles_3 = ["① 핵심 기회 · 모멘텀", "② 원문 실측 핵심 수치", "③ KILLCRITIC 선결 과제"]
            cols_3 = [EMERALD, COBALT, GOLD]
            p_icons = [("spark", "emerald"), ("chart", "cobalt"), ("shield", "gold")]
            for i in range(3):
                cx = 0.55 + i * 4.18
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(2.02), Inches(3.92), Inches(3.68))
                card.fill.solid(); card.fill.fore_color.rgb = card_col; card.line.color.rgb = cols_3[i]
                top = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(2.02), Inches(3.92), Inches(0.56))
                top.fill.solid(); top.fill.fore_color.rgb = cols_3[i]; top.line.fill.background()
                put(top.text_frame, titles_3[i], 13.5, True, BG_NAVY, PP_ALIGN.CENTER)
                add_picto(slide, p_icons[i][0], p_icons[i][1], cx + 1.62, 2.74, 0.68)
                put(slide.shapes.add_textbox(Inches(cx + 0.22), Inches(3.54), Inches(3.48), Inches(2.0)).text_frame,
                    sl["bullets"][i], 13, False, WHITE)
            strip_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(5.86), Inches(12.23), Inches(1.06))
            strip_box.fill.solid(); strip_box.fill.fore_color.rgb = HDR_BAR; strip_box.line.color.rgb = CYAN
            add_picto(slide, "compass", "cyan", 0.72, 6.08, 0.60)
            put(slide.shapes.add_textbox(Inches(1.48), Inches(6.02), Inches(8.6), Inches(0.75)).text_frame,
                "실행 기준선  |  15종 이상의 차트·표·다이어그램·픽토그램으로 검증 수치와 현장 전략을 입체 전개합니다.", 12.2, True, TEXT_SUB)
            add_lux_img(slide, "strategy", 10.65, 5.93, 1.92, GOLD)

        elif kind == "kpi4":
            kcols = [CYAN, EMERALD, GOLD, COBALT]
            ktones = ["cyan", "emerald", "gold", "cobalt"]
            kicons = ["coin", "globe", "chart", "spark"]
            for ki, k in enumerate(data["hero_kpis"][:4]):
                cx = 0.55 + (ki % 2) * 6.22
                cy = 2.04 + (ki // 2) * 2.42
                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(cy), Inches(5.98), Inches(2.18))
                box.fill.solid(); box.fill.fore_color.rgb = card_col; box.line.color.rgb = kcols[ki]
                bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(cy), Inches(0.16), Inches(2.18))
                bar.fill.solid(); bar.fill.fore_color.rgb = kcols[ki]; bar.line.fill.background()
                add_picto(slide, kicons[ki], ktones[ki], cx + 4.92, cy + 0.22, 0.84)
                put(slide.shapes.add_textbox(Inches(cx + 0.34), Inches(cy + 0.18), Inches(4.4), Inches(0.35)).text_frame,
                    f"{k['label']}  ({k['cite']})", 12, True, TEXT_SUB)
                put(slide.shapes.add_textbox(Inches(cx + 0.34), Inches(cy + 0.56), Inches(4.4), Inches(0.75)).text_frame,
                    k["value"], 32, True, kcols[ki])
                put(slide.shapes.add_textbox(Inches(cx + 0.34), Inches(cy + 1.40), Inches(5.4), Inches(0.65)).text_frame,
                    k["context"], 12.2, False, WHITE)

        elif kind == "chart_pct":
            # Left: Beautiful.ai 10-Unit Pictogram Array | Right: 300-DPI Multi-Ring Donut Gauge
            series = data["pct_bars"]
            bcols = [CYAN, COBALT, GOLD, EMERALD]
            btones = ["cyan", "cobalt", "gold", "emerald"]
            bicons = ["chart", "hanok", "lantern", "globe"]
            lpanel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(2.00), Inches(7.55), Inches(4.86))
            lpanel.fill.solid(); lpanel.fill.fore_color.rgb = card_col; lpanel.line.color.rgb = BORDER
            put(slide.shapes.add_textbox(Inches(0.80), Inches(2.12), Inches(7.0), Inches(0.34)).text_frame,
                "BEAUTIFUL.AI 10-UNIT PICTOGRAM ARRAY", 11, True, CYAN_LT)
            for si, it in enumerate(series[:4]):
                ry = 2.54 + si * 1.04
                add_picto(slide, bicons[si % 4], btones[si % 4], 0.78, ry + 0.04, 0.54)
                put(slide.shapes.add_textbox(Inches(1.42), Inches(ry + 0.12), Inches(1.70), Inches(0.45)).text_frame,
                    _trim(it["label"], 11), 13, True, WHITE)
                u_stream = picto.render_unit_pictogram_strip_png(float(it["value"]), tone=btones[si % 4], total_units=10)
                slide.shapes.add_picture(u_stream, Inches(3.16), Inches(ry + 0.08), width=Inches(3.48))
                put(slide.shapes.add_textbox(Inches(6.74), Inches(ry + 0.10), Inches(1.18), Inches(0.46)).text_frame,
                    f"{it['value']}%", 16.5, True, bcols[si % 4], PP_ALIGN.RIGHT)
            rpanel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.30), Inches(2.00), Inches(4.48), Inches(4.86))
            rpanel.fill.solid(); rpanel.fill.fore_color.rgb = HDR_BAR; rpanel.line.color.rgb = CYAN
            add_chart(slide, "donut", 8.58, 2.15, width_in=3.92)

        elif kind == "chart_money":
            # Left: 300-DPI Matplotlib Waterfall/Economic Cascade | Right: 3D Night Lantern Spotlight
            lpanel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(2.00), Inches(8.15), Inches(4.86))
            lpanel.fill.solid(); lpanel.fill.fore_color.rgb = card_col; lpanel.line.color.rgb = BORDER
            add_chart(slide, "waterfall", 0.72, 2.14, width_in=7.80)
            side = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.94), Inches(2.00), Inches(3.84), Inches(4.86))
            side.fill.solid(); side.fill.fore_color.rgb = HDR_BAR; side.line.color.rgb = GOLD
            add_lux_img(slide, "night", 9.16, 2.20, 3.40, GOLD)
            put(slide.shapes.add_textbox(Inches(9.16), Inches(4.32), Inches(3.40), Inches(0.40)).text_frame,
                "●  고부가가치 체류 경제 전환", 13.2, True, GOLD_LT)
            put(slide.shapes.add_textbox(Inches(9.16), Inches(4.78), Inches(3.40), Inches(1.90)).text_frame,
                "야간 체류·공예·공연 결합형 모델이 단기 경유 소비 대비 2배 이상의 지역 부가가치 파급을 이끌어냅니다.", 12, False, TEXT_SUB)

        elif kind == "arch5":
            acols = [MUTED, COBALT, CYAN, GOLD, EMERALD]
            atones = ["cobalt", "cobalt", "cyan", "gold", "emerald"]
            aicons = ["globe", "brain", "layers", "shield", "rocket"]
            for ai, b in enumerate(sl["bullets"][:5]):
                ry = 2.02 + ai * 0.96
                row = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(ry), Inches(12.23), Inches(0.82))
                row.fill.solid(); row.fill.fore_color.rgb = EMERALD_BG if ai >= 3 else card_col; row.line.color.rgb = acols[ai]
                add_picto(slide, aicons[ai], atones[ai], 0.70, ry + 0.12, 0.58)
                tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.40), Inches(ry + 0.16), Inches(0.76), Inches(0.50))
                tag.fill.solid(); tag.fill.fore_color.rgb = acols[ai]; tag.line.fill.background()
                put(tag.text_frame, f"L{ai+1}", 13.5, True, BG_NAVY, PP_ALIGN.CENTER)
                put(slide.shapes.add_textbox(Inches(2.30), Inches(ry + 0.17), Inches(10.25), Inches(0.54)).text_frame,
                    b, 13.2, ai >= 3, WHITE)

        elif kind == "cutaway":
            add_lux_img(slide, "cutaway", 3.98, 2.22, 5.34, CYAN)
            zpos = [(0.55, 2.04), (0.55, 4.50), (9.58, 2.04), (9.58, 4.50)]
            zcols = [EMERALD, CYAN, GOLD, COBALT]
            ztones = ["emerald", "cyan", "gold", "cobalt"]
            zicons = ["hanok", "craft", "lantern", "compass"]
            for zi, z in enumerate(data["cutaway_zones"][:4]):
                zx, zy = zpos[zi]
                zc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(zx), Inches(zy), Inches(3.18), Inches(2.22))
                zc.fill.solid(); zc.fill.fore_color.rgb = card_col; zc.line.color.rgb = zcols[zi]
                add_picto(slide, zicons[zi], ztones[zi], zx + 0.14, zy + 0.14, 0.50)
                put(slide.shapes.add_textbox(Inches(zx + 0.72), Inches(zy + 0.16), Inches(2.34), Inches(0.46)).text_frame,
                    f"{z['no']}. {z['title']}", 11.8, True, zcols[zi])
                put(slide.shapes.add_textbox(Inches(zx + 0.16), Inches(zy + 0.74), Inches(2.86), Inches(1.38)).text_frame,
                    z["desc"], 11.3, False, WHITE)

        elif kind in ("zone_radar", "zone_funnel", "zone_curve"):
            # Distinct 300-DPI chart on LEFT + Evidence cards & mini 3D visual on RIGHT!
            lbox = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(2.00), Inches(6.20), Inches(4.86))
            lbox.fill.solid(); lbox.fill.fore_color.rgb = HDR_BAR; lbox.line.color.rgb = acc_col
            ckey = sl["chart_key"]
            if ckey == "radar":
                add_chart(slide, "radar", 1.18, 2.08, height_in=4.68)
            elif ckey == "funnel":
                add_chart(slide, "funnel", 0.68, 2.28, width_in=5.92)
            else:
                add_chart(slide, "night_curve", 0.68, 2.30, width_in=5.92)

            zicons = [sl.get("icon", "hanok"), "chart", "shield"]
            ztones = [tone_key, "cyan", "gold"]
            for bi, b in enumerate(sl["bullets"][:3]):
                cy = 2.00 + bi * 1.12
                c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.96), Inches(cy), Inches(5.82), Inches(1.00))
                c.fill.solid(); c.fill.fore_color.rgb = card_col; c.line.color.rgb = acc_col if bi == 2 else BORDER
                add_picto(slide, zicons[bi], ztones[bi], 7.10, cy + 0.22, 0.54)
                put(slide.shapes.add_textbox(Inches(7.74), Inches(cy + 0.14), Inches(4.92), Inches(0.76)).text_frame,
                    b, 11.6, bi == 2, WHITE)
            # Bottom-right mini luxury 3D preview + keyMessage
            mini = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.96), Inches(5.38), Inches(5.82), Inches(1.48))
            mini.fill.solid(); mini.fill.fore_color.rgb = HDR_BAR; mini.line.color.rgb = GOLD
            put(slide.shapes.add_textbox(Inches(7.14), Inches(5.50), Inches(3.26), Inches(1.22)).text_frame,
                f"●  현장 실행 포인트\n{_trim(sl['keyMessage'], 72)}", 11.5, True, GOLD_LT)
            add_lux_img(slide, sl.get("image_key", "hero"), 10.52, 5.50, 2.12, GOLD)

        elif kind == "zone_hub":
            # 4-Hub Spatial Dispersion Flow Diagram + Strategy Blueprint 3D
            pct = data["pct_bars"]
            hubs = [
                ("HUB 01", "한옥마을 중심축", "전통 건축·역사 앵커 (초기 유입)", "hanok", "emerald", EMERALD),
                ("HUB 02", f"남부시장 ({pct[0]['value']}%)", "야시장·청년몰·미식 확장", "lantern", "gold", GOLD),
                ("HUB 03", f"덕진공원 ({pct[1]['value'] if len(pct)>1 else 28}%)", "생태 호수·야간 산책 분산", "globe", "cyan", CYAN),
                ("HUB 04", f"객리단길 ({pct[2]['value'] if len(pct)>2 else 25.4}%)", "MZ 크래프트·카페 체류", "craft", "cobalt", COBALT),
            ]
            # Connecting luminous spine
            spine = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(3.15), Inches(10.8), Inches(0.06))
            spine.fill.solid(); spine.fill.fore_color.rgb = EMERALD; spine.line.fill.background()
            for hi, (code, name, desc, ico, tn, col) in enumerate(hubs):
                hx = 0.55 + hi * 3.12
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(hx), Inches(2.04), Inches(2.88), Inches(2.55))
                card.fill.solid(); card.fill.fore_color.rgb = card_col; card.line.color.rgb = col
                add_picto(slide, ico, tn, hx + 1.12, 2.22, 0.64)
                put(slide.shapes.add_textbox(Inches(hx + 0.14), Inches(2.96), Inches(2.60), Inches(0.32)).text_frame, code, 10.5, True, col, PP_ALIGN.CENTER)
                put(slide.shapes.add_textbox(Inches(hx + 0.14), Inches(3.26), Inches(2.60), Inches(0.42)).text_frame, name, 13.5, True, WHITE, PP_ALIGN.CENTER)
                put(slide.shapes.add_textbox(Inches(hx + 0.14), Inches(3.74), Inches(2.60), Inches(0.74)).text_frame, desc, 11.2, False, TEXT_SUB, PP_ALIGN.CENTER)
                if hi < 3:
                    arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(hx + 2.91), Inches(3.04), Inches(0.18), Inches(0.26))
                    arr.fill.solid(); arr.fill.fore_color.rgb = GOLD; arr.line.fill.background()
            # Bottom strategy blueprint + dispersion KPI strip
            bot = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(4.82), Inches(12.23), Inches(2.04))
            bot.fill.solid(); bot.fill.fore_color.rgb = HDR_BAR; bot.line.color.rgb = GOLD
            put(slide.shapes.add_textbox(Inches(0.82), Inches(4.98), Inches(8.1), Inches(1.70)).text_frame,
                "\n".join(f"●  {x}" for x in sl["bullets"][:3]), 12.2, False, WHITE)
            add_lux_img(slide, "strategy", 9.25, 4.98, 3.28, GOLD)

        elif kind == "cases_table":
            # 100% Native Editable PowerPoint Benchmark Table (Left) + Night 3D Spotlight (Right)
            rows = sl["tableRows"]
            add_styled_table(slide, rows, 0.55, 2.02, 8.65, 4.82, [1.85, 3.25, 1.45, 2.10], hi_col=2, hdr_rgb=GOLD)
            side = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.42), Inches(2.02), Inches(3.36), Inches(4.82))
            side.fill.solid(); side.fill.fore_color.rgb = HDR_BAR; side.line.color.rgb = GOLD
            add_lux_img(slide, "night", 9.60, 2.22, 3.00, GOLD)
            put(slide.shapes.add_textbox(Inches(9.60), Inches(4.12), Inches(3.00), Inches(0.40)).text_frame,
                "●  벤치마크 핵심 결론", 13, True, GOLD_LT)
            put(slide.shapes.add_textbox(Inches(9.60), Inches(4.56), Inches(3.00), Inches(2.08)).text_frame,
                "좌측 표는 PowerPoint에서 셀 단위로 직접 편집 가능합니다. 복수 실증 데이터를 교차 검증해 재현 가능한 성공 패턴만 고정했습니다.", 11.6, False, TEXT_SUB)

        elif kind == "global_kr":
            lb = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(2.04), Inches(4.02), Inches(4.80))
            lb.fill.solid(); lb.fill.fore_color.rgb = EMERALD_BG; lb.line.color.rgb = EMERALD
            add_picto(slide, "globe", "emerald", 0.76, 2.24, 0.62)
            put(slide.shapes.add_textbox(Inches(1.48), Inches(2.34), Inches(2.95), Inches(0.45)).text_frame,
                "글로벌 선도 진영 동향", 15, True, EMERALD)
            put(slide.shapes.add_textbox(Inches(0.78), Inches(3.04), Inches(3.56), Inches(3.6)).text_frame,
                "\n\n".join(f"●  {x}" for x in sl["bullets"][:2]), 12.6, False, WHITE)

            mid = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.75), Inches(2.04), Inches(3.82), Inches(4.80))
            mid.fill.solid(); mid.fill.fore_color.rgb = HDR_BAR; mid.line.color.rgb = CYAN
            add_lux_img(slide, "global", 4.93, 2.28, 3.46, CYAN)
            put(slide.shapes.add_textbox(Inches(4.93), Inches(4.42), Inches(3.46), Inches(0.40)).text_frame,
                "●  글로벌 K-헤리티지 네트워크", 13, True, CYAN_LT, PP_ALIGN.CENTER)
            put(slide.shapes.add_textbox(Inches(4.93), Inches(4.90), Inches(3.46), Inches(1.70)).text_frame,
                "해외 유네스코 문화지구와 한국의 지역 문화 자산을 표준 데이터·체류 경험으로 직결하는 글로벌 허브 전략", 11.8, False, TEXT_SUB, PP_ALIGN.CENTER)

            rb = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.75), Inches(2.04), Inches(4.02), Inches(4.80))
            rb.fill.solid(); rb.fill.fore_color.rgb = AMBER_BG; rb.line.color.rgb = GOLD
            add_picto(slide, "hanok", "gold", 8.96, 2.24, 0.62)
            put(slide.shapes.add_textbox(Inches(9.68), Inches(2.34), Inches(2.95), Inches(0.45)).text_frame,
                "한국 · 지역 생태계 포지션", 15, True, GOLD_LT)
            put(slide.shapes.add_textbox(Inches(8.98), Inches(3.04), Inches(3.56), Inches(3.6)).text_frame,
                "\n\n".join(f"●  {x}" for x in sl["bullets"][2:4]), 12.6, False, WHITE)

        elif kind == "split_contrast":
            lb = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(2.04), Inches(5.95), Inches(4.78))
            lb.fill.solid(); lb.fill.fore_color.rgb = EMERALD_BG; lb.line.color.rgb = EMERALD
            add_picto(slide, "spark", "emerald", 0.78, 2.22, 0.62)
            put(slide.shapes.add_textbox(Inches(1.52), Inches(2.34), Inches(4.75), Inches(0.45)).text_frame,
                "확인된 기회 · 성장 모멘텀", 16, True, EMERALD)
            put(slide.shapes.add_textbox(Inches(0.80), Inches(3.02), Inches(5.45), Inches(3.6)).text_frame,
                "\n\n".join(f"●  {x}" for x in sl["bullets"][:2]), 13.4, False, WHITE)

            rb = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.82), Inches(2.04), Inches(5.95), Inches(4.78))
            rb.fill.solid(); rb.fill.fore_color.rgb = AMBER_BG; rb.line.color.rgb = GOLD
            add_picto(slide, "shield", "gold", 7.05, 2.22, 0.62)
            put(slide.shapes.add_textbox(Inches(7.79), Inches(2.34), Inches(4.75), Inches(0.45)).text_frame,
                "현장 제약 · 병목 현실", 16, True, GOLD_LT)
            put(slide.shapes.add_textbox(Inches(7.07), Inches(3.02), Inches(5.45), Inches(3.6)).text_frame,
                "\n\n".join(f"●  {x}" for x in sl["bullets"][2:4]), 13.4, False, WHITE)

        elif kind == "killcritic":
            # Left: 300-DPI 2x2 Risk Quadrant Scatter Plot | Right: 4 Color-Coded Defense Cards
            lbox = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(2.00), Inches(5.35), Inches(4.86))
            lbox.fill.solid(); lbox.fill.fore_color.rgb = HDR_BAR; lbox.line.color.rgb = ROSE
            add_chart(slide, "risk_quad", 0.72, 2.12, width_in=5.00)

            bcols = [ROSE, GOLD, ROSE, EMERALD]
            btones = ["rose", "gold", "rose", "emerald"]
            bicons = ["shield", "coin", "layers", "rocket"]
            bfills = [ROSE_BG, AMBER_BG, ROSE_BG, EMERALD_BG]
            for bi, b in enumerate(sl["bullets"][:4]):
                cy = 2.00 + bi * 1.24
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.14), Inches(cy), Inches(6.64), Inches(1.12))
                card.fill.solid(); card.fill.fore_color.rgb = bfills[bi]; card.line.color.rgb = bcols[bi]
                add_picto(slide, bicons[bi], btones[bi], 6.28, cy + 0.28, 0.54)
                put(slide.shapes.add_textbox(Inches(6.94), Inches(cy + 0.16), Inches(5.68), Inches(0.84)).text_frame,
                    b, 11.8, bi == 3, WHITE)

        elif kind == "x10think":
            acols = [COBALT, EMERALD, GOLD]
            atones = ["cobalt", "emerald", "gold"]
            aicons = ["bulb", "brain", "rocket"]
            headers = ["① 숨은 전제 점검", "② 1차 직접 병목", "③ 2차 생태계 파급"]
            for i in range(3):
                cx = 0.55 + i * 4.22
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(2.06), Inches(3.80), Inches(4.74))
                card.fill.solid(); card.fill.fore_color.rgb = card_col; card.line.color.rgb = acols[i]
                top = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(2.06), Inches(3.80), Inches(0.56))
                top.fill.solid(); top.fill.fore_color.rgb = acols[i]; top.line.fill.background()
                put(top.text_frame, headers[i], 13.5, True, BG_NAVY, PP_ALIGN.CENTER)
                add_picto(slide, aicons[i], atones[i], cx + 1.54, 2.78, 0.72)
                put(slide.shapes.add_textbox(Inches(cx + 0.20), Inches(3.64), Inches(3.40), Inches(3.0)).text_frame,
                    sl["bullets"][i], 12.8, False, WHITE)
                if i < 2:
                    arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(cx + 3.86), Inches(4.15), Inches(0.30), Inches(0.42))
                    arr.fill.solid(); arr.fill.fore_color.rgb = GOLD; arr.line.fill.background()

        elif kind == "timeline":
            # Top: 300-DPI S-Curve Growth Trajectory | Bottom: 5-Node Milestone Cards
            sc_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.98), Inches(12.23), Inches(2.12))
            sc_box.fill.solid(); sc_box.fill.fore_color.rgb = HDR_BAR; sc_box.line.color.rgb = CYAN
            add_chart(slide, "scurve", 1.15, 2.02, width_in=11.00)

            n_tl = min(5, len(data["timeline"]))
            w_card = 12.23 / max(n_tl, 1) - 0.14
            tcols = [CYAN, COBALT, EMERALD, GOLD, CYAN_LT]
            ttones = ["cyan", "cobalt", "emerald", "gold", "cyan"]
            ticons = ["spark", "hanok", "craft", "globe", "rocket"]
            for ti, t in enumerate(data["timeline"][:5]):
                tx = 0.55 + ti * (w_card + 0.14)
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(tx), Inches(4.24), Inches(w_card), Inches(2.64))
                card.fill.solid(); card.fill.fore_color.rgb = card_col; card.line.color.rgb = tcols[ti % 5]
                add_picto(slide, ticons[ti % 5], ttones[ti % 5], tx + 0.12, 4.36, 0.44)
                put(slide.shapes.add_textbox(Inches(tx + 0.64), Inches(4.42), Inches(w_card - 0.74), Inches(0.36)).text_frame,
                    t["period"], 13, True, tcols[ti % 5])
                put(slide.shapes.add_textbox(Inches(tx + 0.14), Inches(4.90), Inches(w_card - 0.28), Inches(1.88)).text_frame,
                    t["event"], 10.8, False, WHITE)

        elif kind == "alt3_matrix":
            # Top: 3 Strategy Header Badges | Bottom: 100% Native Editable Decision Matrix Table
            acols = [COBALT, EMERALD, GOLD]
            atones = ["cobalt", "emerald", "gold"]
            aicons = ["compass", "rocket", "globe"]
            headers = ["A안 · 선검증 경량형", "B안 · 하이브리드 균형 (추천)", "C안 · 플랫폼 전면 주도"]
            for i in range(3):
                cx = 0.55 + i * 4.18
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(2.00), Inches(3.92), Inches(1.18))
                card.fill.solid(); card.fill.fore_color.rgb = EMERALD_BG if i == 1 else card_col; card.line.color.rgb = acols[i]
                add_picto(slide, aicons[i], atones[i], cx + 0.16, 2.28, 0.60)
                put(slide.shapes.add_textbox(Inches(cx + 0.86), Inches(2.12), Inches(2.92), Inches(0.38)).text_frame, headers[i], 12.2, True, acols[i])
                put(slide.shapes.add_textbox(Inches(cx + 0.86), Inches(2.48), Inches(2.92), Inches(0.62)).text_frame,
                    _trim(sl["bullets"][i], 46), 10.5, False, WHITE)
            add_styled_table(slide, sl["matrixRows"], 0.55, 3.36, 12.23, 3.48, [2.33, 3.25, 3.40, 3.25], hi_col=2, hdr_rgb=COBALT)

        else:  # roadmap_rfp
            rcols = [EMERALD, COBALT, GOLD]
            rtones = ["emerald", "cobalt", "gold"]
            ricons = ["rocket", "layers", "globe"]
            for ri in range(3):
                rx = 0.55 + ri * 2.94
                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(rx), Inches(2.04), Inches(2.76), Inches(3.06))
                box.fill.solid(); box.fill.fore_color.rgb = card_col; box.line.color.rgb = rcols[ri]
                add_picto(slide, ricons[ri], rtones[ri], rx + 0.16, 2.20, 0.56)
                put(slide.shapes.add_textbox(Inches(rx + 0.82), Inches(2.30), Inches(1.80), Inches(0.40)).text_frame,
                    f"STEP P{ri}", 14, True, rcols[ri])
                put(slide.shapes.add_textbox(Inches(rx + 0.18), Inches(2.90), Inches(2.40), Inches(2.06)).text_frame,
                    sl["bullets"][ri], 11.8, False, WHITE)
            add_lux_img(slide, "strategy", 9.48, 2.34, 3.24, GOLD)
            rfp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(5.34), Inches(12.23), Inches(1.42))
            rfp.fill.solid(); rfp.fill.fore_color.rgb = EMERALD_BG; rfp.line.color.rgb = EMERALD
            add_picto(slide, "shield", "emerald", 0.74, 5.70, 0.68)
            put(slide.shapes.add_textbox(Inches(1.62), Inches(5.58), Inches(10.95), Inches(0.92)).text_frame,
                sl["bullets"][3], 14, True, CYAN_LT)

    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_pptx))
    return {"path": str(out_pptx), "slide_count": len(prs.slides), "bytes": out_pptx.stat().st_size}


def render_beautiful_mcp_prompt_md(sources: List[Dict[str, Any]], topic: str) -> str:
    """Generate a Beautiful.ai Remote MCP 20-Slide Diverse-Archetype Pictogram Master Prompt (.md)."""
    plan = build_20_slides_plan(sources, topic)
    lines = [
        "# Beautiful.ai × /zzcraft(ps) 원격 MCP 20장 다양화 풀컬러 마스터 프롬프트",
        "",
        f"- **주제**: `{topic}`",
        f"- **생성일시**: {plan['created_at']}",
        "- **표준 규격**: 20장 풀컬러 다크 럭셔리(16:9) · 15+ 비주얼 아키타입 · 7종 데이터 차트(도넛·워터폴·레이더·퍼널·야간곡선·사분면·S커브) · 2종 비교표 · 전 슬라이드 픽토그램 · 20/20 발표자 노트",
        "",
        "---",
        "",
        "## [20-Slide Diverse Blueprint]",
        "",
    ]
    for sl in plan["slides"]:
        lines.append(f"### Slide {sl['no']:02d} — {sl['title']}")
        lines.append(f"- **Archetype**: `{sl['archetype']}` | **Template**: `{sl['beautiful_template']}`")
        lines.append(f"- **Pictogram**: `{sl.get('icon','spark')}` | **Chart**: `{sl.get('chart_key') or 'none'}` | **3D Image**: `{sl.get('image_key') or 'none'}`")
        lines.append(f"- **Core Assertion**: {sl['keyMessage']}")
        for b in sl["bullets"]:
            lines.append(f"  - {b}")
        lines.append(f"- **Speaker Notes**: {sl.get('speakerNotes','')}")
        lines.append("")
    return "\n".join(lines)


def build_shared_deck_payload(sources: List[Dict[str, Any]], topic: str) -> Dict[str, Any]:
    """Assemble full JSON payload (slides + data + 5 luxury images + 7x 300-DPI charts + MCP prompt)."""
    plan = build_20_slides_plan(sources, topic)
    imgs = resolve_slide_luxury_images(topic)
    cb = charts.generate_all_chart_bundle(plan["data"])
    chart_uris = {k: charts.bytes_to_data_uri(v) for k, v in cb.items()}
    return {
        "topic": topic,
        "created_at": plan["created_at"],
        "slides": plan["slides"],
        "data": plan["data"],
        "images": imgs,
        "charts": chart_uris,
        "mcp_prompt": render_beautiful_mcp_prompt_md(sources, topic),
    }


def render_beautiful_web_deck_html(sources: List[Dict[str, Any]], topic: str) -> str:
    """Delegate to craft_ps_multiformat unified renderer for 15+ archetypes (all 7 charts & tables)."""
    import craft_ps_multiformat as multi
    return multi.render_web_deck_html(build_shared_deck_payload(sources, topic))
