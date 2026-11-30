# 포스터 AI 표지 목록

포스터 글과 배치에서 "AI가 만든 것 같다"는 인상을 주는 표지들이다. 3단계 진단에서 기준판의
문장·라벨·박스마다 이 표를 대 본다. 글 표지를 더하거나 고치면 `academic-slides-iterative`의
`references/slide-slop-markers.md`도 같이 고쳐 두 목록이 어긋나지 않게 한다.

출처:
- Wikipedia, "Signs of AI writing" (Wikipedia:Signs of AI writing). 삼항 나열, 상투적 대조,
  굵은 라벨 머리, 콜론 제목, 과한 서식 같은 글쓰기 표지.
- Colin Purrington, "Designing conference posters". 글자 크기, 단어 수, 섹션 이름, 그림 우선 원칙.
- MIT Communication Lab, #betterposter 비평. 큰 한 줄 답은 좋지만 맥락 없는 숫자와 방법이
  빠진 패널은 실험 이유를 숨긴다는 지적.

예시는 NeurIPS 2026 포스터 "Can Large Language Models Develop Gambling Addiction?"에서
왔다. "제출판"은 `upload/poster_submitted_1027.pdf`(10/27), "중간 초안"은 커밋되지 않은
`sections/20_blocks.tex` 작업본, "v2"는 `upload/poster_v2.pdf`(11/22 업로드)다.

## 글 표지

| 표지 | 왜 그렇게 읽히나 | 고치는 법 | 실제 예 (전 → 후) |
|---|---|---|---|
| 콜론으로 나눈 슬로건 | 앞은 광고 문구, 뒤는 설명이라 문장 하나가 두 역할을 한다. 생성 모델이 결론을 "선언 + 풀이"로 짜는 습관과 같다 | 주어와 동사가 있는 평서문 하나로 쓴다. 선언 부분은 버린다 | 제출판 "Handing the bet to the model is enough: all six LLMs go broke more often." → v2 "Bet-size autonomy makes all six LLMs go broke more often and chase losses harder." |
| 말장난·명령형 패널 제목 | 제목이 내용을 말하지 않는다. 독자가 본문을 읽어야 무슨 패널인지 안다 | 실험 대상을 가리키는 명사구나 결론 문장으로 쓴다 | 중간 초안 "Hand over the choice", "Read it inside", "Write it back" → v2 "The slot machine", "A goal of its own", "Inside the model" |
| 굵은 라벨 + 콜론 머리 | "Read: … Write: …"는 문단을 표처럼 쪼갠다. 글 사이 연결이 사라진다 | 라벨을 지우고 주어로 시작하는 문장으로 잇는다 | 제출판 "Read: an SAE readout [2, 3] recovers the risk indicators … Write: the built direction moves Gemma's bet 4.42 SD …" → v2 "A readout on SAE features [2, 3] recovers the risk indicators … A direction built from the model's own high- minus low-bet rounds moves Gemma's bet from 1% to 26% of the balance …" |
| 세미콜론으로 이은 두 주장 | 두 문장을 하나로 묶어 리듬이 기계적이다. 포스터 거리에서 읽기 어렵다 | 마침표로 나눈다 | 제출판 한 줄 답 "…it drifts into gambling-like risk; the risk is readable inside the model, and a direction built from its own bets moves the wager." → v2 "…it drifts into gambling-like risk. That risk is readable inside the model, and changing that state changes the bet." |
| 삼항 나열 | "A, B and C"가 반복되면 내용보다 형식이 먼저 보인다 | 실제로 잰 것만 남기고 나머지는 근거 칸으로 내린다. 셋이 모두 필요하면 한 번만 쓴다 | 제출판 "Betting aggressiveness, loss chasing and extreme bets rise together." → v2 근거 칸에서 기제 숫자 하나로 바꿈: "raises its bet share by 67% on average, against 11% with a fixed bet" |
| 상투적 대조 | "X와 Y는 두 개의 도구다" 식 대구는 멋을 내지만 무엇을 쟀는지 말하지 않는다 | 잰 결과를 그대로 쓴다 | 제출판 "Risk is read on one direction and steered on another: monitor and control knob are two tools." → v2 "Inside the model there is a direction that changes the bet when written into the state." |
| 지나치게 압축된 명사 더미 | 명사 서넛이 붙으면 처음 보는 사람이 풀 수 없다 | 동사를 살려 풀어 쓴다 | 제출판 질문 "Can we read the risk and turn it like a dial?" 의 은유와 "the clinical twin of lost bet control" → v2 "Can the hidden state show the risk and move the bet?", "which clinical criteria call goal escalation" |
| 템플릿 섹션 이름 | "Why it matters", "What this is, and is not", "Takeaway"는 어느 포스터에도 붙는 이름이다 | 학계에서 쓰는 평범한 이름으로 바꾼다 | 제출판 "Why it matters / What this is, and is not / Takeaway" → v2 "Motivation / Scope / Summary" |
| 은유·의인화 결론 | "moving target", "dial" 같은 비유가 결론 자리를 차지하면 근거와 연결이 약하다 | 비유는 하나만, 근거 문장 뒤에 둔다 | 제출판 "A self-set goal becomes a moving target: the model keeps raising it instead of stopping." → v2 "Goal autonomy turns the goal into a moving target that keeps rising mid-game." (비유는 남기고 콜론 제거, 관찰 내용을 붙임) |

## 배치·서식 표지

| 표지 | 왜 그렇게 읽히나 | 고치는 법 | 실제 예 (전 → 후) |
|---|---|---|---|
| 틴트 콜아웃 박스 + 두꺼운 왼쪽 줄 | 챗 UI의 "핵심 요약" 상자와 같은 모양이다. 모든 패널에 있으면 강조가 아니라 장식이 된다 | 박스를 없애고 위쪽 얇은 선 하나와 굵은 글씨로 구분한다 | 제출판 `colback=insightbg, colframe=riskred, leftrule=14pt` → v2 흰 바탕, `toprule=4pt` |
| 대문자 라벨 | INSIGHT, EVIDENCE, HOW WE TESTED IT는 슬라이드 템플릿 말투다. 내용 없이 자리만 차지한다 | 라벨을 지우거나 문장형 소문자로 바꾼다. 결론 제목이 있으면 INSIGHT는 필요 없다 | 제출판 "HOW WE TESTED IT", "INSIGHT", "EVIDENCE" → v2 "How we tested it"만 남기고 나머지 삭제 |
| ✓/✗ 목록 | "This is ✓ / This is not ✗" 두 칸은 범위를 체크리스트로 만든다. 왜 그 범위인지가 빠진다 | 두세 문장의 평서문으로 범위를 쓴다 | 제출판 "✓ This is: Gambling-like behaviour scored with clinical criteria … ✗ This is not: A claim of craving …" → v2 "We score behaviour against clinical criteria and compare conditions within each model … We make no claim that a model craves anything …" |
| 맥락 없는 큰 숫자 | "×2", "0.014 → 0.256"만 크게 있으면 무엇의 몇 배인지, 무엇과 비교했는지 모른다 | 큰 숫자 바로 아래에 비교 대상과 단위를 쓴다. 단위가 직관적인 숫자를 고른다 | 제출판 "×2 19% → 36%", "0.014 → 0.256"(베팅/잔고 비율) → v2 "19% → 36%", "1% → 26%"(잔고 대비 베팅 %) |
| 모든 패널에 같은 큰 숫자 카드 | 같은 모양 카드가 넷 반복되면 대시보드처럼 보이고, 숫자의 무게가 같아 보인다 | 패널마다 기제 숫자 하나만 두고, 결과 숫자(파산률)는 그 뒤에 결과로 붙인다 | 제출판 패널 1 큰 숫자 "0.4% → 72.3%"(파산률) → v2 "11% → 67%"(손실 뒤 베팅 비율 상승, 임상 기준 지표), 파산은 본문 "Bankruptcy follows in every model" |
| 아이콘 장식 | 패널 머리마다 아이콘(동전, 과녁, 다이얼)을 붙이면 템플릿 느낌이 난다 | 방법 그림 안에서 실험 요소를 가리킬 때만 쓴다 | 이전 결과 카드 `\resultcard{\faCoins}{Choosing the bet}…` → v2 카드 제거, 스프라이트는 방법 그림 안에만 |

## 진단할 때 주의

- 표지 하나만 보고 문장을 바꾸지 않는다. 고친 문장이 같은 사실을 담는지, 숫자·모델·단위가
  그대로인지 먼저 본다.
- 사용자가 좋아한 비유나 문장은 표지에 걸려도 "유지"로 남기고 이유를 적는다.
- 고친 문장을 다시 이 표에 대 본다. 콜론을 지우고 세미콜론을 넣는 식의 표지 이동이 흔하다.
