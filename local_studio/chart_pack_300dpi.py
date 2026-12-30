#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ SmartNotebook v3.5 — /zzcraft(ps) Stage 3 · 300-DPI Transparent Matplotlib Chart Pack
=========================================================================================
Generates 7 distinct publication-grade 300-DPI transparent PNG charts (Korean Malgun Gothic,
dark-luxury studio palette, zero clipping, zero external CDN) for native PPTX & Dual-Display HTML.
License: Matplotlib (PSF-based) · NumPy (BSD-3).
"""
from __future__ import annotations

import base64
import io
import math
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

C_CYAN = "#22D3EE"
C_COBALT = "#3B82F6"
C_GOLD = "#F59E0B"
C_GOLD_LT = "#FCD34D"
C_EMERALD = "#10B981"
C_ROSE = "#FB7185"
C_WHITE = "#F8FAFC"
C_MUTED = "#94A3B8"
C_GRID = "#334155"
C_PANEL = "#0F1B33"


def _fig_to_bytes(fig, dpi: int = 300) -> bytes:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, transparent=True, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    return buf.getvalue()


def bytes_to_data_uri(raw: bytes) -> str:
    return "data:image/png;base64," + base64.b64encode(raw).decode("ascii")


def render_donut_gauge_bytes(pct_bars: List[Dict[str, Any]]) -> bytes:
    """S04: Multi-ring concentric radial gauge chart for percentage KPIs (300-DPI)."""
    items = (pct_bars or [
        {"label": "남부시장", "value": 70.0},
        {"label": "덕진공원", "value": 28.0},
        {"label": "객리단길", "value": 25.4},
        {"label": "만족도", "value": 93.8},
    ])[:4]
    colors = [C_CYAN, C_COBALT, C_GOLD, C_EMERALD]

    fig, ax = plt.subplots(figsize=(4.4, 4.4))
    ax.set_aspect("equal")
    ax.axis("off")

    radii = [1.0, 0.80, 0.60, 0.40]
    width = 0.14
    for i, it in enumerate(items):
        val = max(4.0, min(100.0, float(it.get("value", 50))))
        r = radii[i]
        # Background track ring
        ax.pie([100], radius=r, startangle=90, colors=["#1E293B"],
               wedgeprops={"width": width, "edgecolor": "none", "alpha": 0.72})
        # Active luminous arc
        ax.pie([val, 100 - val], radius=r, startangle=90, counterclock=False,
               colors=[colors[i % 4], (0, 0, 0, 0)],
               wedgeprops={"width": width, "edgecolor": "none"})

    top_it = max(items, key=lambda x: float(x.get("value", 0)))
    ax.text(0, 0.05, f"{top_it['value']}%", ha="center", va="center", fontsize=17, fontweight="bold", color=C_EMERALD)
    ax.text(0, -0.13, str(top_it["label"])[:8], ha="center", va="center", fontsize=9.5, fontweight="bold", color=C_WHITE)

    # Compact color legend at bottom
    leg_y = -1.16
    for i, it in enumerate(items):
        lx = -1.05 + (i % 2) * 1.12
        ly = leg_y - (i // 2) * 0.22
        ax.add_patch(patches.Circle((lx, ly), 0.055, color=colors[i % 4]))
        ax.text(lx + 0.10, ly, f"{str(it['label'])[:7]} {it['value']}%", va="center", fontsize=8.8, fontweight="bold", color=C_WHITE)

    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.52, 1.15)
    return _fig_to_bytes(fig)


def render_waterfall_money_bytes(money_bars: List[Dict[str, Any]]) -> bytes:
    """S05: Economic cascade bar/waterfall spectrum chart (300-DPI)."""
    items = (money_bars or [
        {"label": "핵심 소비액", "value": 2197, "display": "2,197억 원"},
        {"label": "투자·시장", "value": 198, "display": "198억 원"},
        {"label": "부가가치", "value": 1240, "display": "1,240억 원"},
        {"label": "생산유발", "value": 3450, "display": "3,450억 원"},
    ])[:4]
    labels = [str(x["label"])[:9] for x in items]
    vals = [max(1.0, float(x["value"])) for x in items]
    disps = [x.get("display") or f"{x['value']}" for x in items]
    colors = [C_GOLD, C_CYAN, C_EMERALD, C_COBALT]

    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.set_facecolor("none")
    x = np.arange(len(labels))
    bars = ax.bar(x, vals, width=0.52, color=colors, edgecolor="#F8FAFC", linewidth=0.9, zorder=3)

    # Trend connector line across tops
    ax.plot(x, vals, color=C_GOLD_LT, marker="o", markersize=6, linewidth=1.6, linestyle="--", alpha=0.85, zorder=4)

    max_v = max(vals) * 1.24
    ax.set_ylim(0, max_v)
    for b, d_txt, col in zip(bars, disps, colors):
        h = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, h + max_v * 0.035, d_txt,
                ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=col)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10, fontweight="bold", color=C_WHITE)
    ax.tick_params(axis="y", colors=C_MUTED, labelsize=8.5)
    ax.yaxis.grid(True, linestyle=":", color=C_GRID, alpha=0.65, zorder=0)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("bottom", "left"):
        ax.spines[sp].set_color(C_GRID)
    ax.set_title("경제·자본 파급 스펙트럼 (실측 기준선 비교)", fontsize=11.5, fontweight="bold", color=C_GOLD_LT, pad=12)
    return _fig_to_bytes(fig)


def render_radar_heritage_bytes() -> bytes:
    """S08: 6-Axis Radar Chart — Current Baseline vs Target Sustainable Model (300-DPI)."""
    categories = ["유산 보존", "야간 체류", "공예 체험", "권역 분산", "스마트 동선", "주민 상생"]
    curr = [82, 38, 45, 34, 48, 52]
    targ = [94, 88, 86, 82, 90, 88]

    N = len(categories)
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]
    curr_c = curr + curr[:1]
    targ_c = targ + targ[:1]

    fig = plt.figure(figsize=(4.8, 4.4))
    ax = fig.add_subplot(111, polar=True)
    ax.set_facecolor("none")
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=9.8, fontweight="bold", color=C_WHITE)
    ax.set_ylim(0, 100)
    ax.set_yticks([25, 50, 75, 100])
    ax.set_yticklabels(["25", "50", "75", "100"], fontsize=7.5, color=C_MUTED)
    ax.yaxis.grid(True, color=C_GRID, linestyle="--", alpha=0.65)
    ax.xaxis.grid(True, color=C_GRID, linestyle="-", alpha=0.55)
    ax.spines["polar"].set_color(C_GRID)

    ax.plot(angles, curr_c, color=C_GOLD, linewidth=2.0, linestyle="--", label="현행 단기방문형")
    ax.fill(angles, curr_c, color=C_GOLD, alpha=0.16)

    ax.plot(angles, targ_c, color=C_EMERALD, linewidth=2.6, label="목표 지속체류형")
    ax.fill(angles, targ_c, color=C_EMERALD, alpha=0.28)

    leg = ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=2, frameon=False, fontsize=9)
    for t in leg.get_texts():
        t.set_color(C_WHITE)
    ax.set_title("6대 핵심 역량 진단 레이더 (현행 vs 목표)", fontsize=11, fontweight="bold", color=C_CYAN, pad=16)
    return _fig_to_bytes(fig)


def render_funnel_conversion_bytes() -> bytes:
    """S09: 4-Stage K-Craft & Stay Experience Conversion Funnel (300-DPI)."""
    stages = [
        ("1단계 · 주간 핵심 유입", 100, C_COBALT, "100% 기준선"),
        ("2단계 · K-크래프트 공예 체험", 52, C_CYAN, "52% 전환 (+18%p)"),
        ("3단계 · 야간 공연·숙박 체류", 31, C_EMERALD, "31% 체류 전환"),
        ("4단계 · 프리미엄 소비·재방문", 19, C_GOLD, "19% 고부가 정착"),
    ]

    fig, ax = plt.subplots(figsize=(5.8, 4.0))
    ax.axis("off")
    ax.set_xlim(-65, 92)
    ax.set_ylim(-0.3, 4.4)

    for i, (lbl, pct, col, note) in enumerate(stages):
        y_top = 3.9 - i * 0.98
        y_bot = y_top - 0.72
        w_top = pct * 0.52
        next_pct = stages[i + 1][1] if i < len(stages) - 1 else pct * 0.72
        w_bot = next_pct * 0.52

        poly = patches.Polygon(
            [(-w_top, y_top), (w_top, y_top), (w_bot, y_bot), (-w_bot, y_bot)],
            closed=True, facecolor=col, edgecolor=C_WHITE, linewidth=1.1, alpha=0.88,
        )
        ax.add_patch(poly)
        ym = (y_top + y_bot) / 2
        ax.text(0, ym, f"{pct}%", ha="center", va="center", fontsize=13.5, fontweight="bold", color="#060B17")
        ax.text(56, ym + 0.12, lbl, ha="left", va="center", fontsize=9.8, fontweight="bold", color=C_WHITE)
        ax.text(56, ym - 0.14, note, ha="left", va="center", fontsize=8.8, fontweight="bold", color=col)

    ax.text(12, 4.22, "체류·고부가 전환 퍼널 (방문 → 체험 → 체류 → 재방문)", ha="center", fontsize=11, fontweight="bold", color=C_GOLD_LT)
    return _fig_to_bytes(fig)


def render_dual_curve_night_bytes() -> bytes:
    """S10: Hourly Dwell & Spend Dual-Series Area Curve (Day-Trip vs Night-Stay) (300-DPI)."""
    hours = ["10시", "12시", "14시", "16시", "18시", "20시", "22시"]
    x = np.arange(len(hours))
    day_only = np.array([42, 78, 95, 72, 34, 18, 8])
    night_stay = np.array([44, 80, 96, 86, 92, 88, 56])

    fig, ax = plt.subplots(figsize=(6.0, 3.8))
    ax.set_facecolor("none")

    ax.plot(x, day_only, color=C_MUTED, linewidth=2.0, linestyle="--", marker="o", markersize=5, label="기존 당일치기형 (16시 급락)")
    ax.fill_between(x, day_only, color=C_MUTED, alpha=0.14)

    ax.plot(x, night_stay, color=C_GOLD, linewidth=2.8, marker="o", markersize=6.5, label="야간경관·공연 체류형 (2차 피크)")
    ax.fill_between(x, day_only, night_stay, where=(night_stay >= day_only), color=C_GOLD, alpha=0.26)

    # Highlight evening uplift zone
    ax.annotate("+2.6배 체류·소비 확장", xy=(5, 88), xytext=(3.1, 102),
                arrowprops=dict(arrowstyle="->", color=C_CYAN, lw=1.8),
                fontsize=9.8, fontweight="bold", color=C_CYAN)

    ax.set_xticks(x)
    ax.set_xticklabels(hours, fontsize=9.5, fontweight="bold", color=C_WHITE)
    ax.set_ylim(0, 118)
    ax.tick_params(axis="y", colors=C_MUTED, labelsize=8.5)
    ax.yaxis.grid(True, linestyle=":", color=C_GRID, alpha=0.65)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("bottom", "left"):
        ax.spines[sp].set_color(C_GRID)
    leg = ax.legend(loc="lower left", frameon=True, facecolor=C_PANEL, edgecolor=C_GRID, fontsize=8.8)
    for t in leg.get_texts():
        t.set_color(C_WHITE)
    ax.set_title("시간대별 체류·소비 지수 곡선 (야간 경제 전환 효과)", fontsize=11, fontweight="bold", color=C_GOLD_LT, pad=10)
    return _fig_to_bytes(fig)


def render_risk_quadrant_bytes() -> bytes:
    """S15: KILLCRITIC 2x2 Risk Impact vs Likelihood Quadrant Scatter Matrix (300-DPI)."""
    fig, ax = plt.subplots(figsize=(5.0, 4.4))
    ax.set_facecolor(C_PANEL)

    # Quadrant tint zones
    ax.axvspan(50, 100, ymin=0.5, ymax=1.0, color=C_ROSE, alpha=0.18)
    ax.axvspan(0, 50, ymin=0.5, ymax=1.0, color=C_GOLD, alpha=0.12)
    ax.axvspan(50, 100, ymin=0.0, ymax=0.5, color=C_GOLD, alpha=0.12)
    ax.axvspan(0, 50, ymin=0.0, ymax=0.5, color=C_EMERALD, alpha=0.14)

    ax.axhline(50, color=C_GRID, linestyle="--", linewidth=1.2)
    ax.axvline(50, color=C_GRID, linestyle="--", linewidth=1.2)

    pts = [
        ("R1 홍보과열", 70, 86, C_ROSE, 270, (0, 10)),
        ("R2 TCO 누수", 86, 68, C_GOLD, 290, (0, -11)),
        ("R3 수용성 병목", 58, 56, C_ROSE, 250, (0, -11)),
        ("R4 파일럿 방어", 25, 28, C_EMERALD, 290, (0, 11)),
    ]
    for lbl, px, py, col, sz, (dx, dy) in pts:
        ax.scatter([px], [py], s=sz, color=col, edgecolor=C_WHITE, linewidth=1.6, zorder=5)
        ax.text(px + dx, py + dy, lbl, ha="center", va="center", fontsize=9.2, fontweight="bold", color=C_WHITE, zorder=6)

    ax.text(96, 95, "고위험 · 즉시 차단", ha="right", va="top", fontsize=8.5, fontweight="bold", color=C_ROSE)
    ax.text(4, 5, "안전 통제 구간", ha="left", va="bottom", fontsize=8.5, fontweight="bold", color=C_EMERALD)

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_xlabel("발생 가능성 (Likelihood)", fontsize=9.5, fontweight="bold", color=C_WHITE)
    ax.set_ylabel("사업 파급도 (Impact)", fontsize=9.5, fontweight="bold", color=C_WHITE)
    ax.tick_params(colors=C_MUTED, labelsize=8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("bottom", "left"):
        ax.spines[sp].set_color(C_GRID)
    ax.set_title("KILLCRITIC 4대 리스크 2×2 매트릭스", fontsize=11, fontweight="bold", color=C_ROSE, pad=10)
    return _fig_to_bytes(fig)


def render_scurve_timeline_bytes(timeline: List[Dict[str, Any]]) -> bytes:
    """S17: S-Curve Adoption & Ecosystem Growth Trajectory (300-DPI)."""
    tl = (timeline or [
        {"period": "2024"}, {"period": "2025"}, {"period": "2026"}, {"period": "2027"}, {"period": "2030+"}
    ])[:5]
    n = len(tl)
    xs = np.linspace(0, n - 1, 120)
    # Smooth S-curve sigmoid from 15 to 96
    mid = (n - 1) * 0.52
    ys = 14 + 84 / (1 + np.exp(-1.55 * (xs - mid)))

    fig, ax = plt.subplots(figsize=(10.6, 2.35))
    ax.set_facecolor("none")

    ax.plot(xs, ys, color=C_CYAN, linewidth=3.0, zorder=3)
    ax.fill_between(xs, 0, ys, color=C_CYAN, alpha=0.14, zorder=2)

    node_x = np.arange(n)
    node_y = 14 + 84 / (1 + np.exp(-1.55 * (node_x - mid)))
    cols = [C_CYAN, C_COBALT, C_EMERALD, C_GOLD, C_GOLD_LT]
    for i in range(n):
        ax.scatter([node_x[i]], [node_y[i]], s=115, color=cols[i % 5], edgecolor=C_WHITE, linewidth=1.8, zorder=5)
        ax.text(node_x[i], node_y[i] + 10.5, str(tl[i].get("period", f"T{i+1}")),
                ha="center", va="bottom", fontsize=9.8, fontweight="bold", color=cols[i % 5])

    ax.set_xlim(-0.35, n - 0.65)
    ax.set_ylim(0, 122)
    ax.axis("off")
    ax.text(0.0, 110, "도입·기반 구축기", fontsize=8.8, fontweight="bold", color=C_MUTED)
    ax.text((n - 1) * 0.45, 110, "현장 TCO 실증·검증기", fontsize=8.8, fontweight="bold", color=C_EMERALD)
    ax.text((n - 1) * 0.80, 110, "권역 확산·표준 정착기", fontsize=8.8, fontweight="bold", color=C_GOLD_LT)
    return _fig_to_bytes(fig)


def generate_all_chart_bundle(data: Dict[str, Any]) -> Dict[str, bytes]:
    """Generate all 7 distinct 300-DPI transparent PNG charts in one batch."""
    return {
        "donut": render_donut_gauge_bytes(data.get("pct_bars", [])),
        "waterfall": render_waterfall_money_bytes(data.get("money_bars", [])),
        "radar": render_radar_heritage_bytes(),
        "funnel": render_funnel_conversion_bytes(),
        "night_curve": render_dual_curve_night_bytes(),
        "risk_quad": render_risk_quadrant_bytes(),
        "scurve": render_scurve_timeline_bytes(data.get("timeline", [])),
    }
