# 신용보증기금 P-CBO·P-CBS 편입현황 대시보드

신보 P-CBO(국내·신보글로벌 해외)·P-CBS 편입기업 현황(발행금액·추정 잔액·발행조건)과 편입추천 안내자료를 보여 주는 정적 웹사이트입니다.

- 사이트: https://gainaxmania.github.io/pcbo-dashboard/ (GitHub Pages, `main` 브랜치 맨 위 폴더)
- 데이터 범위: 2020년 1월 ~ 2026년 11월 발행분 (P-CBO 171회차 + 신보글로벌 7회차 + P-CBS 3회차, 13,062건)

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `index.html` | PC 화면 (휴대폰으로 열면 `m/` 로 자동 이동) |
| `m/index.html` | 모바일 화면 |
| `data/pcbo-dart.json` | 편입기업 데이터 (PC·모바일 공용) |
| `docs/2026-07-pcbo-guide.pdf` | 편입추천 프로그램 안내(2026.7) 원문 |
| `source/data-raw/` | DART에서 뽑은 원본 CSV·XLSX, 마스킹 기업명 복원표 |
| `tools/build_data.py` | 원본 CSV → `data/pcbo-dart.json` 재생성 스크립트 |
| `source/build-scripts-history/` | 처음 만들 때 쓴 스크립트(참고용, 그대로는 실행 안 됨) |
| `NOTES.md` | 데이터 규칙·디자인·문구 등 지켜야 할 결정 사항 |

## 다른 PC에서 이어서 작업하기

1. Git 설치 후, **기존 프로젝트(retro archive 등)와 다른 빈 폴더**에서 받습니다.
   ```
   cd C:\Users\<사용자>\Documents
   git clone https://github.com/gainaxmania/pcbo-dashboard.git
   cd pcbo-dashboard
   ```
   → `pcbo-dashboard` 라는 새 폴더가 생기므로 다른 프로젝트 폴더와 겹치지 않습니다.
   다른 저장소 폴더 **안**에서 clone 하지 마세요.
2. 수정 전에 항상 최신본을 받습니다: `git pull`
3. 화면 확인 (데이터를 fetch 하므로 파일을 더블클릭하면 안 열립니다):
   ```
   python -m http.server 8000
   ```
   브라우저에서 http://localhost:8000 (PC), http://localhost:8000/m/?view=m (모바일)
4. 수정 후 올리기:
   ```
   git add -A
   git commit -m "무엇을 고쳤는지"
   git push
   ```
   `main` 에 push 하면 1~2분 뒤 사이트에 반영됩니다.

Claude Code로 작업할 때는 이 폴더를 열고 시작하면 `CLAUDE.md` 를 읽고 규칙을 따릅니다.

## 데이터 갱신

- 화면 데이터는 `data/pcbo-dart.json` 하나입니다. 바꾸면 PC·모바일이 함께 바뀝니다.
- 새 회차 추가: `source/data-raw/` 의 CSV **맨 아래**에 같은 열 형식으로 행을 추가 → `python tools/build_data.py`
  (CSV 행 순서로 id가 매겨지고 기업명 복원표가 그 id를 쓰므로, 중간에 끼워 넣으면 복원 이름이 어긋납니다.)
- 마스킹 기업명을 새로 복원하면 `source/data-raw/기업명_복원_매핑.json` 에 `"D행번호": "기업명"` 을 추가합니다.
- 잔액은 화면(JS)이 기준일·차환 규칙으로 다시 계산합니다(`NOTES.md` 참고).
- 발행조건표(제22차)와 편입안내 요약은 `index.html`, `m/index.html` 안에 직접 들어 있습니다. **두 파일을 함께** 고치세요.

## 올리면 안 되는 자료

이 저장소는 공개(public)입니다. 신보가 공개하지 않은 자료(주간사 간담회 자료, P-CBS IM 등)는 올리지 마세요.
`.gitignore` 에 일부 파일명이 막혀 있지만, 올리기 전에 `git status` 로 한 번 더 확인하세요.

## 자동 전환 규칙

- PC로 `/` → PC 화면, PC로 `/m/` → PC 화면으로 이동
- 휴대폰으로 `/` → `/m/` 로 이동, 모바일의 「PC 화면」 → `/?view=pc` (같은 창에서는 PC 유지)
- PC 화면 「모바일」 → `/m/?view=m` (PC에서 모바일 미리보기)
- 태블릿은 PC 화면
