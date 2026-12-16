# 페이지 부품

body.html은 아래 순서로 쓴다. 스타일은 `assets/style.css`에 다 있고, `make_page.py`가 head와 Copy 버튼 스크립트를 붙인다. 전체 예시는 `assets/example-body.html`.

디자인: 지하철 노선도. 흰 바탕(밤에는 #0e1116), 노선 색 빨강 `var(--red)`, 파랑 `var(--blue)`, 노랑 `var(--amber)`, 초록 `var(--green)`. 글꼴은 Figtree(라틴) + Pretendard(한글). 정거장마다 왼쪽 굵은 세로선과 동그란 역 표시가 노선 색으로 그려진다. 페이지마다 머리 띠 색을 바꿔 구분한다(`--header`).

## 머리 (첫 화면)

```html
<header>
 <div class="wrap">
  <h1>3단계 DQN 노트</h1>
  <p>이 노트가 다루는 것과 출발점 두 문장.</p>
  <div class="lead"><span>약 25분</span><span>1단계 노트를 읽었다고 가정</span></div>
  <figure><img src="img/deep.jpg" alt="그림이 보여 주는 내용을 문장으로" width="1200" height="675"></figure>
 </div>
</header>
```

첫 그림은 주제 전체를 한 장에 보여 주는 것(루프, 비교, 전체 알고리즘). 첫 그림만 `loading="lazy"`를 빼고, img에는 width/height를 적는다.

## 정거장 목록 (상단 고정)

```html
<nav><div class="scroll">
 <a href="#net" style="--c:var(--blue)"><i></i>표에서 신경망으로</a>
 ...
 <a href="#quiz" style="--c:var(--ink)"><i></i>셀프 체크</a>
</div></nav>
<div class="route">
```

노선 색은 2개씩 묶는다(빨강 2 → 파랑 2 → 노랑 2 → 초록 1~2 → 종점은 `var(--ink)`). 구현 지도 정거장은 초록.

## 정거장

```html
<section id="net" style="--c:var(--blue)">
 <p class="st">정거장 2</p>
 <h2>요점을 말하는 제목</h2>
 <p class="ask">앞 정거장에서 남은 문제 한 문장. 그래서 이번 정거장이 필요하다.</p>
 <p class="core">이 문장만 읽어도 개념이 잡히는 한두 문장.</p>
 <figure><img src="img/x.jpg" alt="..." loading="lazy" width="1200" height="675"><figcaption>그림에서 무엇을 보면 되는지.</figcaption></figure>
 <p>그림을 읽는 법 위주의 짧은 설명.</p>
 <div class="ours"><b>우리 프로젝트에서는</b>실제 설정값, 실제 결과 숫자, 그 값의 의미.</div>
 <details class="codebox"><summary>코드로 보면: 무엇을 하는 코드인지</summary>
  <pre>코드</pre>
 </details>
</section>
```

첫 정거장에는 `.ask`를 빼거나 "왜 이 노트가 필요한가"로 쓴다. 그림은 정거장마다 1장 이상이고, 코드는 본문에 펼치지 않는다.

정거장 안에서 골라 쓰는 부품:

| 부품 | 쓰는 곳 | 마크업 |
|---|---|---|
| 용어 카드 | 용어 3~6개를 나란히 정의할 때 | `<div class="terms"><div><b>State(상태) s</b><span>뜻</span></div>...</div>` |
| 공식 | 핵심 식 한 줄 | `<div class="formula">새 Q = 기존 Q + α × (...)</div>` (sub, sup 사용) |
| 단계 | 순서가 있는 설명 | `<ol class="steps"><li><b>이름</b> 설명</li></ol>` |
| 계산 예시 | 숫자를 넣어 한 번 직접 계산 | `<div class="calc" style="--c:var(--green)"><div><span>식</span><span>값</span></div>...</div>` 마지막 줄이 굵게 |
| 주의, 결정 필요 | Claude 분석, 제안, 다음 단계 후보 | `<div class="why" style="--c:var(--amber)"><b>결정 필요: ...</b>내용</div>` |
| 그림 두 장 | 비교(전/후, A/B) | `<div class="pair"><figure>...</figure><figure>...</figure></div>` |
| 앞에서 남은 문제 | 정거장 첫 줄, 위아래를 잇는 다리 | `<p class="ask">...</p>` |
| 코드 토글 | 개념 정거장 끝, 구현 지도 | `<details class="codebox"><summary>코드로 보면: ...</summary><pre>코드</pre></details>` 접힌 채로 시작, pre에 자동 Copy 버튼. `<`는 `&lt;`, `>`는 `&gt;`로 |
| 게임 캡처 | 개념을 사용자 게임 장면으로 보일 때 | `scripts/annotate.py`로 동그라미, 라벨을 얹은 jpg를 일반 figure로 |
| 막대 | 사용자 결과 수치 비교 | `.bars` + 스크립트(1단계 노트의 차원의 저주 정거장 참고) |
| 작은 회색 각주 | 예시 숫자, 나눗셈으로 나온 값 | `<p style="font-size:14px;color:var(--mute)">...</p>` |

작은 그림(가로 500px 이하)이나 세로 그림은 `style="max-width:420px"`.

## 구현 지도 정거장 (구현 정보를 요청받았을 때)

1. 핵심 한 문장: 기존 코드의 어느 뼈대를 따라가면 되는지
2. 파일 배치(제안): `.terms`로 파일별 역할, 추가할 의존성
3. 고칠 순서: `ol.steps`로 파일과 순서만. 핵심 코드(사용자 코드의 이름에 맞춘 실행 가능한 예시)는 `details.codebox` 안에
4. 학습 루프에서 바뀌는 부분
5. 놓치기 쉬운 결정: `ol.steps`로 3~5개. 사용자 프로젝트에서 이미 피한 버그가 다시 생길 곳을 먼저
6. 설정 한눈에: `.ours`에 사용자 문서의 시작값을 그대로, 문서에 없는 값은 따로 표시

## 종점: 셀프 체크

```html
<section id="quiz" style="--c:var(--ink)">
 <p class="st">종점</p>
 <h2>셀프 체크</h2>
 <p>눌러서 답을 확인하세요.</p>
 <details><summary>1. 질문?</summary><p>30초 안에 말할 수 있는 답.</p></details>
</section>
</div>
```

## 이전/다음 노트와 footer

```html
<div class="wrap"><a class="next" href="다음 노트 URL">다음 노트: 4단계 REINFORCE →</a><a class="next" href="...">← 이전 노트: ...</a></div>
<footer><div class="wrap">
 <p><b>그림 출처</b></p>
 <p>출처, 라이선스, 한국어로 바꾼 그림 목록.</p>
 <p>프로젝트 수치 출처, 코드 확인 범위, 제안으로 표시한 부분.</p>
</div></footer>
```

이전/다음 링크는 모든 페이지를 게시해 URL이 나온 뒤 `edit_version`으로 `<footer><div class="wrap">` 앞에 넣는다.
