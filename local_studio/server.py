#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ SmartNotebook Audio & Stitch MP4 Studio — Local Unlimited $0 Web Server
===============================================================================
Pure Python 3 stdlib ThreadingHTTPServer + Range-aware media streaming (MP4/MP3).
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import pathlib
import re
import sys
import urllib.parse
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict

APP_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

import notebook_core as core  # noqa: E402
import infographic_studio as infog  # noqa: E402
import slide_studio_20 as slide20  # noqa: E402
import craft_ps_multiformat as craft_ps  # noqa: E402
import mds_studio as mds_eng  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

INDEX_HTML = APP_DIR / "index.html"


def _json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, ensure_ascii=False).encode("utf-8")


class SmartNotebookHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args: Any) -> None:
        pass

    def _send_json(self, obj: Any, status: int = 200) -> None:
        body = _json_bytes(obj)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: pathlib.Path, download_name: str = "") -> None:
        if not path.is_file():
            self._send_json({"ok": False, "error": "파일을 찾을 수 없습니다."}, 404)
            return
        total = path.stat().st_size
        ctype = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        if path.suffix.lower() == ".svg":
            ctype = "image/svg+xml"
        elif path.suffix.lower() == ".mp4":
            ctype = "video/mp4"
        elif path.suffix.lower() == ".mp3":
            ctype = "audio/mpeg"
        elif path.suffix.lower() == ".pptx":
            ctype = "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        elif path.suffix.lower() == ".docx":
            ctype = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        elif path.suffix.lower() == ".pdf":
            ctype = "application/pdf"
        elif path.suffix.lower() == ".html":
            ctype = "text/html; charset=utf-8"
        elif path.suffix.lower() in (".md", ".srt", ".txt"):
            ctype = "text/plain; charset=utf-8"

        range_hdr = self.headers.get("Range")
        if range_hdr and range_hdr.startswith("bytes="):
            try:
                spec = range_hdr.replace("bytes=", "").split(",")[0]
                start_s, end_s = spec.split("-", 1)
                start = int(start_s) if start_s else 0
                end = int(end_s) if end_s else total - 1
                end = min(end, total - 1)
                length = max(0, end - start + 1)
                with path.open("rb") as f:
                    f.seek(start)
                    data = f.read(length)
                self.send_response(206)
                self.send_header("Content-Type", ctype)
                self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Range", f"bytes {start}-{end}/{total}")
                self.send_header("Content-Length", str(len(data)))
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(data)
                return
            except Exception:
                pass

        data = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        if download_name:
            enc_name = urllib.parse.quote(download_name)
            self.send_header("Content-Disposition", f"attachment; filename*=UTF-8''{enc_name}")
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self) -> Dict[str, Any]:
        clen = int(self.headers.get("Content-Length", "0") or 0)
        if clen <= 0:
            return {}
        raw = self.rfile.read(min(clen, 45_000_000))
        return json.loads(raw.decode("utf-8"))

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        try:
            if path in ("/", "/index.html"):
                self._send_file(INDEX_HTML)
                return

            if path == "/favicon.ico":
                self.send_response(204)
                self.end_headers()
                return

            if path == "/api/health":
                self._send_json({
                    "ok": True,
                    "app": "ZZ SmartNotebook v3.0 — NanoBanana3 Context Icons & 10~30m Audio Studio",
                    "version": "3.0.0-nanobanana3-10to30m",
                    "capabilities": {
                        "ffmpeg": bool(core.find_ffmpeg()),
                        "offline_local_tts": core.HAS_OFFLINE_SAPI or core.HAS_PIPER or core.HAS_KOKORO,
                        "edge_tts_edu": core.HAS_EDGE_TTS,
                        "nanobanana3_icon_gen": True,
                        "min_duration_min": 10,
                        "max_duration_min": 30,
                        "pil": core.HAS_PIL,
                        "bs4": core.HAS_BS4,
                        "pdf_pypdf_bsd3": core.HAS_PYPDF,
                        "docx": core.HAS_DOCX,
                        "self_authored_guard": True,
                    },
                })
                return

            if path == "/api/state":
                st = core.load_state()
                icons = core.ensure_preset_icons()
                sources_light = [{k: v for k, v in s.items() if k != "text"} for s in st.get("sources", [])]
                self._send_json({
                    "ok": True,
                    "topic": st.get("topic") or core.infer_notebook_topic(st.get("sources", [])),
                    "sources": sources_light,
                    "owner_domains": st.get("owner_domains", []),
                    "default_owner_domains": core.DEFAULT_OWNER_DOMAINS,
                    "ownership_audit": core.get_ownership_audit_tail(15),
                    "selected_icon": st.get("selected_icon", "preset:nb3_icon_01_factory.png"),
                    "icons": icons,
                    "voices": core.VOICE_PRESETS,
                    "voicegroup_announcers": core.get_announcer_voice_list(),
                    "last_outputs": st.get("last_outputs", {}),
                })
                return

            if path == "/api/voicegroup":
                self._send_json({"ok": True, "voices": core.get_announcer_voice_list()})
                return

            if path == "/api/ownership/audit":
                self._send_json({"ok": True, "logs": core.get_ownership_audit_tail(50)})
                return

            if path == "/api/discover":
                items = core.discover_research_perple_files()
                self._send_json({"ok": True, "count": len(items), "files": items})
                return

            if path == "/api/icons":
                self._send_json({"ok": True, "icons": core.ensure_preset_icons()})
                return

            if path.startswith("/api/icon-file/"):
                parts = path.split("/", 4)
                if len(parts) >= 5:
                    kind = parts[3]
                    fname = pathlib.Path(urllib.parse.unquote(parts[4])).name
                    target = (core.ASSETS_DIR / fname) if kind == "preset" else (core.ICONS_DIR / fname)
                    self._send_file(target)
                    return

            if path.startswith("/api/output/"):
                parts = path.split("/", 4)
                if len(parts) >= 5:
                    job_id = pathlib.Path(parts[3]).name
                    fname = pathlib.Path(urllib.parse.unquote(parts[4])).name
                    target = core.OUTPUTS_DIR / job_id / fname
                    dl = fname if qs.get("download", ["0"])[0] == "1" else ""
                    self._send_file(target, download_name=dl)
                    return

            self._send_json({"ok": False, "error": f"Unknown path: {path}"}, 404)
        except core.OwnershipViolationError as ov:
            self._send_json({"ok": False, "error": ov.reason, "code": ov.code}, 403)
        except Exception as exc:
            self._send_json({"ok": False, "error": str(exc)}, 500)

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        try:
            body = self._read_json()

            if path == "/api/topic":
                st = core.load_state()
                st["topic"] = (body.get("topic") or "").strip()[:120]
                core.save_state(st)
                self._send_json({"ok": True, "topic": st["topic"]})
                return

            if path == "/api/owner-domains":
                st = core.load_state()
                raw_doms = body.get("domains") or []
                cleaned = sorted({re.sub(r"^https?://", "", d.strip().lower()).split("/")[0] for d in raw_doms if d.strip()})
                st["owner_domains"] = cleaned
                core.save_state(st)
                self._send_json({"ok": True, "owner_domains": cleaned})
                return

            if path == "/api/sources/upload":
                filename = body.get("filename") or "uploaded.txt"
                owner_attested = bool(body.get("owner_attested", False))
                b64 = body.get("content_base64") or ""
                if "," in b64 and b64.startswith("data:"):
                    b64 = b64.split(",", 1)[1]
                raw = base64.b64decode(b64)
                text, origin = core.parse_file_bytes(filename, raw)
                provenance = core.verify_self_authored_source(filename, text, origin, owner_attested=owner_attested)
                st = core.load_state()
                rec = core.add_source_record(st, filename, origin, text, meta=f"{len(raw):,} bytes", provenance=provenance)
                self._send_json({"ok": True, "source": rec, "topic": st["topic"]})
                return

            if path == "/api/sources/import-local":
                paths = body.get("paths") or ([] if not body.get("path") else [body["path"]])
                owner_attested = bool(body.get("owner_attested", True))
                st = core.load_state()
                added = []
                blocked = []
                for p_str in paths:
                    p = pathlib.Path(p_str)
                    if not p.is_file():
                        continue
                    text, origin = core.parse_file_bytes(p.name, p.read_bytes())
                    try:
                        provenance = core.verify_self_authored_source(p.name, text, origin, owner_attested=owner_attested, local_path=str(p))
                        rec = core.add_source_record(st, p.name, origin, text, meta=str(p.parent.name), provenance=provenance)
                        added.append(rec)
                    except core.OwnershipViolationError as ov:
                        blocked.append({"name": p.name, "reason": ov.reason, "code": ov.code})
                if not added and blocked:
                    self._send_json({"ok": False, "error": blocked[0]["reason"], "code": blocked[0]["code"], "blocked": blocked}, 403)
                    return
                self._send_json({"ok": True, "added": added, "blocked": blocked, "topic": st["topic"]})
                return

            if path == "/api/sources/url":
                url = (body.get("url") or "").strip()
                owner_attested = bool(body.get("owner_attested", False))
                if not url:
                    self._send_json({"ok": False, "error": "URL을 입력하세요."}, 400)
                    return
                st = core.load_state()
                verified_url = core.verify_self_authored_url(url, owner_attested=owner_attested, owner_domains=st.get("owner_domains", []))
                title, text = core.fetch_url_source(verified_url)
                provenance = core.verify_self_authored_source(title, text, "URL", owner_attested=owner_attested)
                rec = core.add_source_record(st, title, "URL", text, meta=verified_url, provenance=provenance)
                self._send_json({"ok": True, "source": rec, "topic": st["topic"]})
                return

            if path == "/api/sources/text":
                title = (body.get("title") or "직접 입력 메모").strip()
                text = (body.get("text") or "").strip()
                owner_attested = bool(body.get("owner_attested", False))
                provenance = core.verify_self_authored_source(title, text, "Text", owner_attested=owner_attested)
                st = core.load_state()
                rec = core.add_source_record(st, title, "Text", text, meta="직접 입력", provenance=provenance)
                self._send_json({"ok": True, "source": rec, "topic": st["topic"]})
                return

            if path == "/api/sources/toggle":
                sid = body.get("id")
                st = core.load_state()
                for s in st["sources"]:
                    if s["id"] == sid:
                        s["enabled"] = bool(body.get("enabled", not s.get("enabled", True)))
                active = core.get_active_sources(st)
                if active:
                    st["topic"] = core.infer_notebook_topic(active)
                core.save_state(st)
                self._send_json({"ok": True, "topic": st["topic"]})
                return

            if path == "/api/sources/solo":
                sid = body.get("id")
                st = core.load_state()
                for s in st["sources"]:
                    s["enabled"] = (s["id"] == sid)
                active = core.get_active_sources(st)
                if active:
                    st["topic"] = core.infer_notebook_topic(active)
                core.save_state(st)
                self._send_json({"ok": True, "topic": st["topic"]})
                return

            if path == "/api/sources/delete":
                sid = body.get("id")
                st = core.load_state()
                st["sources"] = [s for s in st["sources"] if s["id"] != sid]
                core.save_state(st)
                self._send_json({"ok": True})
                return

            if path == "/api/sources/clear":
                st = core.load_state()
                st["sources"] = []
                st["topic"] = ""
                core.save_state(st)
                self._send_json({"ok": True})
                return

            if path == "/api/icons/upload":
                filename = body.get("filename") or "stitch_icon.png"
                b64 = body.get("content_base64") or ""
                if "," in b64 and b64.startswith("data:"):
                    b64 = b64.split(",", 1)[1]
                raw = base64.b64decode(b64)
                icon_rec = core.save_uploaded_stitch_icon(filename, raw)
                st = core.load_state()
                st["selected_icon"] = icon_rec["id"]
                core.save_state(st)
                self._send_json({"ok": True, "icon": icon_rec, "icons": core.ensure_preset_icons()})
                return

            if path == "/api/icons/nanobanana3-generate":
                st = core.load_state()
                topic = (body.get("topic") or st.get("topic") or "스마트노트북 스튜디오").strip()
                situation = body.get("situation", "factory")
                custom_prompt = body.get("prompt", "")
                icon_rec = core.generate_nanobanana3_context_icon(topic=topic, situation=situation, custom_prompt=custom_prompt)
                st["selected_icon"] = icon_rec["id"]
                core.save_state(st)
                self._send_json({"ok": True, "icon": icon_rec, "icons": core.ensure_preset_icons()})
                return

            if path == "/api/icons/select":
                st = core.load_state()
                st["selected_icon"] = body.get("icon_id") or "preset:nb3_icon_01_factory.png"
                core.save_state(st)
                self._send_json({"ok": True, "selected_icon": st["selected_icon"]})
                return

            if path == "/api/studio/generate":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다. 먼저 자료를 추가해 주세요."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                st["topic"] = topic
                bundle = core.extract_notebook_bundle(active, topic)
                bundle["slides"] = slide20.build_20_slides_plan(active, topic)["slides"]
                bundle["mindmap_svg"] = core.render_mindmap_svg(bundle["mindmap"])
                core.save_state(st)
                self._send_json({"ok": True, "bundle": bundle})
                return

            if path == "/api/chat":
                st = core.load_state()
                active = core.get_active_sources(st)
                query = (body.get("query") or "").strip()
                codes = body.get("codes") or ["/HUMAN"]
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                res = core.answer_question(query, active, codes, topic)
                self._send_json({"ok": True, **res})
                return

            if path == "/api/podcast/script":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                mode = body.get("mode", "full")
                target_minutes = max(10, min(30, int(body.get("target_minutes") or 10)))
                lang = body.get("lang", "ko")
                bundle = core.extract_notebook_bundle(active, topic)
                script = core.generate_podcast_script(
                    active, topic, mode=mode, target_minutes=target_minutes, lang=lang,
                    kpis=bundle["hero_kpis"], contrast=bundle["contrast_pairs"], keywords=bundle["keywords"],
                )
                self._send_json({"ok": True, "target_minutes": target_minutes, "script": script, "cliche_audit": core.audit_ai_cliches(" ".join(t["text"] for t in script))})
                return

            if path == "/api/podcast/build":
                st = core.load_state()
                active = core.get_active_sources(st)
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active) or "ZZ SmartNotebook").strip()
                target_minutes = max(10, min(30, int(body.get("target_minutes") or 10)))
                dynamic_icons = bool(body.get("dynamic_icons", True))
                turns = body.get("turns")
                source_sents = []
                if active:
                    merged = "\n".join(s["text"] for s in active)
                    clean = re.sub(r"[#*`>|]+", " ", merged)
                    source_sents = [core.humanize_text(re.sub(r"\s+", " ", x).strip()) for x in re.split(r"(?<=[\.\!\?다요])\s+|\n+", clean) if 28 <= len(x.strip()) <= 240]
                if not turns:
                    if not active:
                        self._send_json({"ok": False, "error": "소스 또는 팟캐스트 대본을 먼저 준비하세요."}, 400)
                        return
                    bundle = core.extract_notebook_bundle(active, topic)
                    turns = core.generate_podcast_script(active, topic, mode=body.get("mode", "full"), target_minutes=target_minutes, lang=body.get("lang", "ko"), kpis=bundle["hero_kpis"], contrast=bundle["contrast_pairs"], keywords=bundle["keywords"])
                icon_id = body.get("icon_id") or st.get("selected_icon", "preset:nb3_icon_01_factory.png")
                aspect = body.get("aspect", "16:9")
                make_mp4 = bool(body.get("make_mp4", True))
                tts_engine = body.get("tts_engine", "zzvoicegroup_qwen3_modal")
                host_a_voice_id = body.get("host_a_voice_id", core.DEFAULT_HOST_A_VOICE_ID)
                host_b_voice_id = body.get("host_b_voice_id", core.DEFAULT_HOST_B_VOICE_ID)
                lang = body.get("lang", "ko")
                res = core.build_podcast_and_mp4(
                    topic=topic, turns=turns, icon_id=icon_id, aspect=aspect,
                    make_mp4=make_mp4, tts_engine=tts_engine,
                    host_a_voice_id=host_a_voice_id, host_b_voice_id=host_b_voice_id,
                    lang=lang, target_minutes=target_minutes,
                    dynamic_icons=dynamic_icons, source_sents=source_sents,
                )
                st.setdefault("last_outputs", {})["podcast"] = res
                core.save_state(st)
                self._send_json({"ok": True, "result": res})
                return

            if path == "/api/export/pptx":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                job_id = f"pptx_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_pptx = out_dir / f"{core.safe_slug(topic)}_20slides_beautiful_picto.pptx"
                res_p = slide20.export_20_slides_pptx(active, topic, out_pptx)
                self._send_json({
                    "ok": True,
                    "filename": out_pptx.name,
                    "slide_count": res_p["slide_count"],
                    "bytes": res_p["bytes"],
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_pptx.name)}?download=1",
                })
                return

            if path == "/api/export/beautiful-deck":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                html_str = slide20.render_beautiful_web_deck_html(active, topic)
                job_id = f"bdeck_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_html = out_dir / f"{core.safe_slug(topic)}_beautiful_20slides_deck.html"
                out_html.write_text(html_str, encoding="utf-8")
                self._send_json({
                    "ok": True,
                    "filename": out_html.name,
                    "bytes": out_html.stat().st_size,
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}?download=1",
                    "preview_url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}",
                })
                return

            if path == "/api/export/beautiful-mcp":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                prompt_md = slide20.render_beautiful_mcp_prompt_md(active, topic)
                job_id = f"bmcp_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_md = out_dir / f"{core.safe_slug(topic)}_beautiful_ai_mcp_prompt.md"
                out_md.write_text(prompt_md, encoding="utf-8")
                self._send_json({
                    "ok": True,
                    "filename": out_md.name,
                    "bytes": out_md.stat().st_size,
                    "prompt_md": prompt_md,
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_md.name)}?download=1",
                })
                return

            if path == "/api/export/dual-ps-studio":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                html_str = craft_ps.render_direct_craft_dual_studio_html(active, topic)
                job_id = f"dualps_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_html = out_dir / f"{core.safe_slug(topic)}_direct_craft_dual_studio.html"
                out_html.write_text(html_str, encoding="utf-8")
                self._send_json({
                    "ok": True,
                    "filename": out_html.name,
                    "bytes": out_html.stat().st_size,
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}?download=1",
                    "preview_url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}",
                })
                return

            if path == "/api/export/craft-pdf":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                job_id = f"cpdf_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_pdf = out_dir / f"{core.safe_slug(topic)}_20slides_16x9.pdf"
                res_pdf = craft_ps.export_craft_pdf_slides(active, topic, out_pdf)
                self._send_json({
                    "ok": True,
                    "filename": out_pdf.name,
                    "bytes": res_pdf["bytes"],
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_pdf.name)}?download=1",
                })
                return

            if path == "/api/export/craft-docx":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                job_id = f"cdocx_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_docx = out_dir / f"{core.safe_slug(topic)}_20slides_교안유인물.docx"
                res_dx = craft_ps.export_craft_docx_handout(active, topic, out_docx)
                self._send_json({
                    "ok": True,
                    "filename": out_docx.name,
                    "bytes": res_dx["bytes"],
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_docx.name)}?download=1",
                })
                return

            if path == "/api/export/marp-mds":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                marp_md = mds_eng.generate_marp_markdown(active, topic)
                html_str = mds_eng.render_standalone_marp_html(marp_md, topic)
                job_id = f"mds_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                slug = core.safe_slug(topic)
                out_md = out_dir / f"{slug}_marp_20slides.md"
                out_html = out_dir / f"{slug}_stackedit_marp_studio.html"
                out_md.write_text(marp_md, encoding="utf-8")
                out_html.write_text(html_str, encoding="utf-8")
                self._send_json({
                    "ok": True,
                    "md_filename": out_md.name,
                    "md_url": f"/api/output/{job_id}/{urllib.parse.quote(out_md.name)}?download=1",
                    "html_filename": out_html.name,
                    "preview_url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}",
                    "marp_md": marp_md,
                })
                return

            if path == "/api/export/infographic":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                theme = body.get("theme", "ivory")
                layout = body.get("layout", "poster_vertical")
                fmt = body.get("format", "html")  # html | png | pdf
                regen = bool(body.get("force_regenerate_art", False))

                html_str = infog.render_flagship_infographic_html(
                    active, topic, theme=theme, layout=layout, force_regenerate_art=regen
                )
                job_id = f"info_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                slug = core.safe_slug(topic)
                out_html = out_dir / f"{slug}_editorial_infographic.html"
                out_html.write_text(html_str, encoding="utf-8")

                if fmt == "png":
                    out_png = out_dir / f"{slug}_2K_infographic.png"
                    ok = infog.export_infographic_2k_png(html_str, out_png, layout=layout)
                    if not ok:
                        self._send_json({"ok": False, "error": "2K PNG 렌더링 실패"}, 500)
                        return
                    self._send_json({
                        "ok": True,
                        "filename": out_png.name,
                        "bytes": out_png.stat().st_size,
                        "url": f"/api/output/{job_id}/{urllib.parse.quote(out_png.name)}?download=1",
                        "preview_url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}",
                    })
                    return
                if fmt == "pdf":
                    out_pdf = out_dir / f"{slug}_infographic.pdf"
                    ok = core.export_headerless_pdf(html_str, out_pdf)
                    if not ok:
                        self._send_json({"ok": False, "error": "PDF 변환 실패"}, 500)
                        return
                    self._send_json({
                        "ok": True,
                        "filename": out_pdf.name,
                        "bytes": out_pdf.stat().st_size,
                        "url": f"/api/output/{job_id}/{urllib.parse.quote(out_pdf.name)}?download=1",
                        "preview_url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}",
                    })
                    return

                self._send_json({
                    "ok": True,
                    "filename": out_html.name,
                    "bytes": out_html.stat().st_size,
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}?download=1",
                    "preview_url": f"/api/output/{job_id}/{urllib.parse.quote(out_html.name)}",
                })
                return

            if path == "/api/export/mindmap":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                bundle = core.extract_notebook_bundle(active, topic)
                svg = core.render_mindmap_svg(bundle["mindmap"])
                job_id = f"map_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                out_svg = out_dir / f"{core.safe_slug(topic)}_mindmap.svg"
                out_svg.write_text(svg, encoding="utf-8")
                self._send_json({
                    "ok": True,
                    "filename": out_svg.name,
                    "bytes": out_svg.stat().st_size,
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_svg.name)}?download=1",
                })
                return

            if path == "/api/export/doc":
                st = core.load_state()
                active = core.get_active_sources(st)
                if not active:
                    self._send_json({"ok": False, "error": "활성화된 소스가 없습니다."}, 400)
                    return
                topic = (body.get("topic") or st.get("topic") or core.infer_notebook_topic(active)).strip()
                doc_kind = body.get("kind", "briefing")  # briefing | study_guide | timeline | faq
                fmt = body.get("format", "md")  # md | html | pdf
                bundle = core.extract_notebook_bundle(active, topic)
                md_map = {
                    "briefing": bundle["docs"]["briefing_md"],
                    "study_guide": bundle["docs"]["study_guide_md"],
                    "timeline": bundle["docs"]["timeline_md"],
                    "faq": bundle["docs"]["faq_md"],
                }
                md_text = md_map.get(doc_kind, bundle["docs"]["briefing_md"])
                job_id = f"doc_{datetime.now().strftime('%H%M%S')}"
                out_dir = core.OUTPUTS_DIR / job_id
                out_dir.mkdir(parents=True, exist_ok=True)
                slug = f"{core.safe_slug(topic)}_{doc_kind}"

                if fmt == "md":
                    out_p = out_dir / f"{slug}.md"
                    out_p.write_text(md_text, encoding="utf-8")
                elif fmt == "html":
                    out_p = out_dir / f"{slug}.html"
                    out_p.write_text(core.render_doc_html(f"{topic} - {doc_kind}", md_text), encoding="utf-8")
                else:
                    out_p = out_dir / f"{slug}.pdf"
                    ok_pdf = core.export_headerless_pdf(core.render_doc_html(f"{topic} - {doc_kind}", md_text), out_p)
                    if not ok_pdf:
                        self._send_json({"ok": False, "error": "PDF 변환 브라우저(Edge/Chrome)를 찾지 못했습니다."}, 500)
                        return

                self._send_json({
                    "ok": True,
                    "filename": out_p.name,
                    "bytes": out_p.stat().st_size,
                    "url": f"/api/output/{job_id}/{urllib.parse.quote(out_p.name)}?download=1",
                })
                return

            self._send_json({"ok": False, "error": f"Unknown API endpoint: {path}"}, 404)
        except core.OwnershipViolationError as ov:
            self._send_json({"ok": False, "error": ov.reason, "code": ov.code}, 403)
        except Exception as exc:
            self._send_json({"ok": False, "error": str(exc)}, 500)


def main() -> None:
    parser = argparse.ArgumentParser(description="ZZ SmartNotebook Audio & Stitch MP4 Studio Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8791)
    parser.add_argument("--open", action="store_true", help="Open browser automatically")
    args = parser.parse_args()

    core.ensure_preset_icons()
    srv = ThreadingHTTPServer((args.host, args.port), SmartNotebookHandler)
    url = f"http://{args.host}:{args.port}/"
    print("=" * 84)
    print("  ZZ SmartNotebook Audio & Stitch MP4 Studio ($0 Clean-Room Unlimited)")
    print(f"  Server URL : {url}")
    print(f"  FFmpeg     : {core.find_ffmpeg()}")
    print(f"  Edge-TTS   : {'OK' if core.HAS_EDGE_TTS else 'MISSING'}")
    print("=" * 84)
    if args.open:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n[STOP] Server shutting down.")
        srv.server_close()


if __name__ == "__main__":
    main()
