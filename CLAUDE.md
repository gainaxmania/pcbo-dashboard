# 작업 규칙

- 정적 사이트. 화면 원본은 `index.html`(PC)·`m/index.html`(모바일). 화면 변경은 두 파일을 함께 고친다.
- 데이터는 `data/pcbo-dart.json`. 원본 CSV를 바꿨으면 `python tools/build_data.py` 로 다시 만든다. JSON을 손으로 고칠 때는 CSV·복원표와 어긋나지 않게 한다.
- 지켜야 할 문구·디자인·잔액 규칙은 `NOTES.md` 를 따른다.
- 공개 저장소: 신보 비공개 자료(간담회 자료, P-CBS IM)는 절대 커밋하지 않는다.
- 확인은 `python -m http.server` 로 띄워서 한다. `main` 에 push 하면 GitHub Pages에 바로 반영되므로 확인 후 push.
