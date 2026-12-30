# APPLIED_TECH_SBOM — ZZ SmartNotebook Audio & Custom Icon MP4 Studio (`v2.0 Legal-Hardened`)

> **적용 거버넌스**: `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` Clean-Room 5중 방어막 + **A·B·C안 상용 법적 무결화 완료**  
> **비용**: `$0.00` (유료 API 락인 `0건` · 외부 CDN `0건` · AGPL 혼입 `0건` · 타인 저작물 업로드 자동 차단)

## 1. 채택 오픈소스 Software Bill of Materials (SBOM)
| 구성 요소 | 라이선스 | 용도 | Clean-Room · 상용 안전 격리 |
| :--- | :--- | :--- | :--- |
| Python 3 Standard Library (`http.server`, `wave`, `zipfile`, `urllib`) | PSF License | 로컬 무제한 웹서버·상태저장·본인 소유권 가드·ZIP 추출 | 순수 표준 라이브러리 |
| BeautifulSoup4 (`bs4`) | MIT | 본인 소유 HTML/웹 본문 파싱 | Permissive 라이브러리 |
| `pypdf` | **BSD-3** | PDF 텍스트 추출 (**AGPL `PyMuPDF` 완전 제거**) | 100% 상용 안전 Permissive |
| `python-pptx` | MIT | 12장 수정가능 16:9 네이티브 PPTX 생성 | Permissive 라이브러리 |
| `python-docx` | MIT | 본인 DOCX 문서 원문 추출 | Permissive 라이브러리 |
| Pillow (`PIL`) | HPND (MIT-CMU) | 커스텀 아이콘 규격화·0-Tofu 한국어 턴 프레임 렌더링 | Permissive 라이브러리 |
| Windows OS 내장 `System.Speech` SAPI5 + FFmpeg 보이스 셰이핑 | **OS 기본 오프라인 엔진 (기본값)** | 100% 오프라인 상용 안전 2인 팟캐스트 음성 합성 | 네트워크 `0%` · 비공식 외부 엔드포인트 호출 `0건` |
| `piper-tts` / `kokoro-onnx` (선택적 확장 슬롯) | MIT / Apache-2.0 | 오프라인 로컬 신경망 TTS 확장 지원 | Permissive 오프라인 모델 |
| `edge-tts` (선택적 비영리·강의 실습 전용 모드) | 선택 옵션 (기본 OFF) | 개인 학습·대학 강의 실습용 보조 음성 | 상용 기본값에서 완전 분리 |
| FFmpeg (`ffmpeg.exe`) | 외부 CLI 바이너리 | WAV/MP3 결합·2화자 EQ/피치 분리·실시간 `showwaves`·H.264/AAC MP4 | **외부 CLI 프로세스(`subprocess`) 완전 격리** |
| Vanilla HTML5 / CSS3 / JavaScript (ES2020) | 독자 코드 (Zero-CDN) | 3패널 스튜디오 UI·마인드맵·슬라이드·플래시카드·퀴즈 | 외부 CDN `0건` 자립 번들 |

## 2. 2차적 저작물 작성권 침해 원천 차단 (3중 본인 생성 자료 가드)
1. **본인 생성·소유 서약 필수화**: `owner_attested=true` 없이는 파일·URL·텍스트 업로드 `HTTP 403` 차단.
2. **타인 저작물 자동 패턴 차단**: `무단 전재`, `재배포 금지`, `All Rights Reserved`, `© / Copyright`, `ISBN`, `유료 구독자 전용`, 국내외 언론사 바이라인 감지 시 **`HTTP 403 Forbidden` 즉시 거부**.
3. **외부 타인 URL 원천 차단**: 기본 허용 본인 도메인(`localhost`, `127.0.0.1`, `zzarchive.kr`) 및 사용자가 직접 등록한 본인 소유 도메인 외 모든 외부 URL은 접속 전 `HTTP 403` 차단.
4. **불변 감사 원장**: 모든 허용(`ALLOWED`) 및 차단(`BLOCKED`) 시도를 `workspace_data/ownership_audit.jsonl`에 SHA-256 해시와 함께 영구 기록.

## 3. Clean-Room 독립 프로젝트 고지
- 본 소프트웨어(`ZZ SmartNotebook Studio`)는 **Google, NotebookLM, Microsoft와 무관한 100% 독립 오픈소스 프로젝트**입니다.
- 타사 상표·소스코드·독점 프롬프트·UI 에셋 복제 `0%`, 하드코딩된 유료 API 키 `0건`을 유지합니다.
