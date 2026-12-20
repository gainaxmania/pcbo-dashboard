# 지난 작업 스크립트 (참고용)

2026-11 대시보드를 처음 만들 때 Claude 작업 공간에서 쓴 일회성 스크립트입니다.
`site/`, `up/`, `gen/`, `/mnt/project-files/...` 같은 당시 작업 경로를 가리키므로 **그대로는 실행되지 않습니다.**
어떤 규칙으로 데이터를 만들고 화면을 고쳤는지 확인할 때만 보세요.

- `convert.py` → 지금은 `tools/build_data.py` 로 정리됨(실행 가능)
- `match.py`, `match_cbs.py`, `parse_up.py` → 마스킹 기업명 복원(결과는 `source/data-raw/기업명_복원_*.csv`, `기업명_복원_매핑.json`)
- `patch*.py`, `import.js`, `gen.py` → 화면(HTML) 수정 이력. 최신 화면은 저장소 맨 위 `index.html`, `m/index.html` 이 원본입니다.
