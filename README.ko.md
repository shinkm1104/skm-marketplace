# skm-marketplace

[English](README.md) | **한국어**

내가 쓰는 모든 스킬을 용도별 플러그인 4개(위키, 코딩, 취업, 범용)로 묶은 개인 Claude 플러그인 마켓플레이스입니다.
한 번 추가해 두면 Claude 앱, Claude Code, 다른 컴퓨터에서 같은 스킬을 쓸 수 있습니다.

## 설치

**Claude 앱 (웹, 데스크톱, 모바일)**
Customize → Plugins → Add marketplace → `shinkm1104/skm-marketplace`를 추가한 뒤 필요한 플러그인을 설치합니다.

**Claude Code**
```
/plugin marketplace add shinkm1104/skm-marketplace
/plugin install career-skills@skm-marketplace
```

**로컬 폴더 (플러그인을 쓰지 않는 Claude Code / Codex)**
`plugins/<플러그인>/skills/`의 스킬 폴더를 `~/.claude/skills/`에 복사합니다.
한 컴퓨터에서는 플러그인과 로컬 폴더 중 하나만 쓰세요. 둘 다 쓰면 스킬이 중복됩니다.

## 플러그인

### wiki-skills — 위키용
옵시디언 LLM 위키(볼트 `llm-wiki`)용 스킬입니다.

| 스킬 | 하는 일 |
|---|---|
| wiki-save | 새 자료나 대화 내용을 위키 노트로 저장하고 index/log를 갱신 |
| wiki-ask | 위키를 근거로 질문에 답변: JD 매칭, 이력서 소재, 면접 답변 |
| wiki-check | 건강 점검: 고아 노트, 깨진 링크, 출처 없는 수치, 이름 규칙 위반 |
| morning-plan | 오늘의 데일리 플랜을 `03_기록`에 작성 |

### dev-skills — 코딩용
| 스킬 | 하는 일 |
|---|---|
| ponytail | 동작하는 가장 단순한 해법을 강제(YAGNI), lite / full / ultra |
| harness-loop-graph | 근거 기반 완료 확인을 갖춘 Harness-Loop-Graph 에이전트 워크플로우를 설치 |
| how | 코드가 어떻게 동작하는지, 무엇이 어디에 있어야 하는지 설명 |
| why | 코드·이슈·문서에서 설계 근거와 이력을 찾아냄 |
| teach | `how`와 `why`를 합쳐 하나의 쉬운 설명으로 제공 |
| impeccable | 프론트엔드 디자인 비평·감사·다듬기 (명령 23개) |
| graphify | 코드베이스나 문서를 질의 가능한 지식 그래프로 변환 |

### career-skills — 취업용
| 스킬 | 하는 일 |
|---|---|
| hiring-prep-doc-feedback | 이력서·자소서·포트폴리오에 대한 리서치 기반 피드백 |
| hiring-prep-interview | 채용공고를 분석해 맞춤 면접 예상 질문 세트를 생성 |
| hiring-prep-coding-test | 회사의 코딩테스트를 조사해 연습 플랜을 생성 |
| hiring-sim-resume-review | ATS와 리크루터 스크리닝 시뮬레이션 |
| hiring-sim-resume-redteam | 면접관이 파고들 지점을 찾고 수치·GitHub·블로그 링크를 대조 |
| hiring-sim-portfolio-review | 포트폴리오 품질과 기술적 의사결정을 평가 |
| hiring-sim-portfolio-redteam | 면접관 관점의 포트폴리오 레드팀 |
| hiring-sim-interview | 기술·인성·임원 면접을 시뮬레이션 |
| hiring-sim-coding-test | 회사 스타일의 문제를 출제하고 제출 코드를 채점 |
| hiring-sim-pipeline | 회사의 채용 전 과정을 처음부터 끝까지 시뮬레이션 |
| kevin-feedback | 고정된 리뷰어 말투로 이력서 피드백 |
| portfolio-build | 이력서·PDF·이미지로 HTML 슬라이드 포트폴리오를 제작 |

### general-skills — 범용
| 스킬 | 하는 일 |
|---|---|
| interview-me | 추측을 붙여 한 번에 질문 하나씩 물어 진짜 의도를 확정하고, 이력서·면접용 경험도 끌어내는 인터뷰어 |
| grill-me | 계획·설계를 라운드마다 추천 답과 함께 집요하게 캐물어 검증하는 인터뷰 (mattpocock/skills 출처, grilling 필요) |
| grilling | grill-me가 호출하는 인터뷰 엔진: 설계 트리를 따라 공통 이해에 이를 때까지 질문 (mattpocock/skills 출처) |
| feynman-junior | 호기심 많은 후배 개발자 페르소나로 내 설명의 빈틈을 확인 |
| side-project-pm | 사이드 프로젝트 아이디어·PRD·출시를 사업 관점에서 점검 |
| ruthless-productivity-trainer | 목표·우선순위·실행 계획에 대한 직설적이고 정확한 피드백 |
| agent-reach | 에이전트가 웹 플랫폼과 세션에 접근하게 함 |
| course-creator | 튜터 루프를 갖춘 적응형 학습 코스를 생성·진행 |
| study-notes | 모르는 개념을 휴대폰으로 읽을 학습 노트 페이지로 정리. 공개 라이선스 실제 그림에 한국어 라벨, 내 프로젝트 연결, 구현 지도, 셀프 체크 |

## 스킬 추가
1. 용도(위키 / 코딩 / 취업 / 범용)에 맞는 플러그인을 골라 `plugins/<플러그인>/skills/<스킬 이름>/`에 스킬 폴더를 넣습니다(`SKILL.md` 필수).
2. 설명과 분류를 기존 스킬들과 어울리게 맞추고, 두 README에 모두 적습니다.
3. 해당 플러그인의 `.claude-plugin/plugin.json`에서 `version`을 올립니다.
4. push한 뒤 앱에서 마켓플레이스를 업데이트합니다(또는 `/plugin marketplace update skm-marketplace`).

## 참고
- career-skills: 공통 `hiring-common/` 폴더를 각 hiring-* 스킬에 복사해 플러그인 안에서 경로가 풀리도록 했습니다.
- impeccable: macOS 바이너리(`scripts/bin/darwin-arm64`)는 포함하지 않았습니다.
- course-creator: `dogfood/` 예시 코스는 포함하지 않았습니다.
- portfolio-build는 PDF 이미지 추출에 `pip install pymupdf`가 필요합니다.
