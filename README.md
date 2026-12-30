# ZZ SmartBook — 5대 모듈 AI 노트북 스튜디오 (`$0` Clean-Room)

[![Live on Vercel](https://img.shields.io/badge/Vercel-Live-000?logo=vercel)](https://zzsmartbook.vercel.app/zzsmartbook)
[![HuggingFace Space](https://img.shields.io/badge/HuggingFace-Space-FFD21E?logo=huggingface)](https://huggingface.co/spaces/zzsystems/zzsmartbook)

구글 스타일 시작페이지(`/zzsmartbook`)에서 본인 생성 자료를 투입해 **5대 전문 스튜디오**를 무제한·`$0`으로 구동하는 Clean-Room 오픈소스 프로젝트입니다.

## 라이브 배포 URL
- **시작페이지 (`/zzsmartbook`)**: https://zzsmartbook.vercel.app/zzsmartbook
- **오디오 팟캐스트 (`/zzsmartbook(audio)`)**: https://zzsmartbook.vercel.app/zzsmartbook(audio)
- **나노바나나3 비디오 (`/zzsmartbook(video)`)**: https://zzsmartbook.vercel.app/zzsmartbook(video)
- **3-Track 인포그래픽 (`/zzsmartbook(info)`)**: https://zzsmartbook.vercel.app/zzsmartbook(info)
- **20장 다양화 슬라이드 (`/zzsmartbook(ps)`)**: https://zzsmartbook.vercel.app/zzsmartbook(ps)
- **Marp · StackEdit 마크다운슬라이드 (`/zzsmartbook(mds)`)**: https://zzsmartbook.vercel.app/zzsmartbook(mds)
- **HuggingFace Space**: https://huggingface.co/spaces/zzsystems/zzsmartbook
- **AWS CloudFront Archive**: https://www.zzarchive.kr/apps/024-zzsmartbook/apps/024-zzsmartbook/

## 로컬 풀스택 엔진 실행 (`local_studio/`)
```powershell
cd local_studio
python server.py --port 8791 --open
```
- **20장 풀컬러 PPTX** (`python-pptx`, 7종 300-DPI Matplotlib 차트, 2종 네이티브 표, 14종 픽토그램, 20/20 발표자 노트)
- **16:9 PDF 슬라이드** + **DOCX 발표 교안** + **10~30분 팟캐스트 MP4** (`FFmpeg` · `/zzvoicegroup`)
- **법적 안전성**: `pypdf`(BSD-3 · AGPL 제거), 3중 본인 저작물 보호 가드, 외부 CDN 0건, Permissive 오픈소스 전용 ([APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)).
