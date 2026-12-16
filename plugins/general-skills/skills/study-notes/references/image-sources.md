# 그림 찾기

조건: 그 개념을 실제로 잘 설명한 그림이고, 다시 써도 되는 라이선스가 확인된 것. 라이선스를 확인 못 하면 쓰지 않는다. 교과서(예: Sutton & Barto), 유료 강의, 블로그 그림은 저작권이 있으니 쓰지 않는다.

## 1순위: 오픈 라이선스 강의 저장소

강의 저장소는 그림이 개념 설명용으로 그려져 있고 라이선스가 저장소 단위로 명확하다.

| 분야 | 저장소 | 라이선스 | 그림 위치 |
|---|---|---|---|
| 강화학습 | huggingface/deep-rl-class | Apache-2.0 | `huggingface.co/datasets/huggingface-deep-rl-course/course-images/resolve/main/en/unitN/*.jpg` |

새 분야면 GitHub에서 그 분야 강의 저장소를 찾아 `gh api repos/OWNER/REPO --jq .license` 로 라이선스부터 확인한다.

강의 문서(mdx/md)에서 그림 URL을 뽑는 법:

```bash
for f in unit3/deep-q-algorithm unit4/policy-gradient; do
  curl -s "https://raw.githubusercontent.com/huggingface/deep-rl-class/main/units/en/$f.mdx" \
   | grep -oE 'https://huggingface.co/datasets/[^ )"]+\.(png|jpg|gif)'
done | sort -u > list.txt
mkdir -p raw && while read u; do curl -sL -o "raw/$(echo $u | sed 's|.*/en/||; s|/|_|g')" "$u"; done < list.txt
```

단원 목록은 `gh api repos/huggingface/deep-rl-class/contents/units/en/unit3 --jq '.[].name'`.
deep-rl-class 단원 지도: unit1 기초(루프, 보상, 할인, 탐험), unit2 Q-learning과 벨만(그림은 `en/unit3/`에 있음), unit3 DQN(그림 `en/unit4/`), unit4 policy gradient(그림 `en/unit6/`), unit6 actor-critic(그림 `en/unit8/`), unit8 PPO(그림 `en/unit9/`). 단원 번호와 그림 폴더 번호가 어긋나니 mdx에서 URL을 뽑아 쓴다.

## 2순위: Wikimedia Commons

API로 검색하고 파일마다 라이선스와 작가를 확인한다(CC0, Public domain, CC BY, CC BY-SA만). 검색 결과가 엉뚱한 그림(그림 작품, PDF)일 때가 많으니 제목을 보고 거른다.

```bash
api="https://commons.wikimedia.org/w/api.php"
q=$(python -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "Markov decision process")
curl -s -A "study-notes/1.0" "$api?action=query&list=search&srnamespace=6&format=json&srlimit=15&srsearch=$q" \
 | PYTHONIOENCODING=utf-8 python -c "import json,sys;[print(x['title']) for x in json.load(sys.stdin)['query']['search']]"
# 라이선스와 작가
curl -s -A "study-notes/1.0" "$api?action=query&prop=imageinfo&iiprop=extmetadata&format=json&titles=File:Markov_Decision_Process.svg" \
 | PYTHONIOENCODING=utf-8 python -c "import json,sys,re
for p in json.load(sys.stdin)['query']['pages'].values():
  m=p['imageinfo'][0]['extmetadata'];print(m['LicenseShortName']['value'],'|',re.sub('<[^>]+>','',m['Artist']['value']))"
# 원본 받기
curl -sL -A "study-notes/1.0" -o mdp.svg "https://commons.wikimedia.org/wiki/Special:FilePath/Markov_Decision_Process.svg"
```

Windows 콘솔은 cp949라 출력에 `PYTHONIOENCODING=utf-8`이 필요하다. CC BY-SA 그림을 바꿔 쓰면 같은 라이선스와 출처를 footer에 적는다.

## 3순위: 사용자 프로젝트의 그림과 수치

맞는 공개 그림이 없으면(예: 차원의 저주) 사용자 저장소의 실제 결과 그림(docs/img 등)을 쓰거나, 사용자 결과 수치를 페이지의 막대(`.bars`)로 보여 준다. 개념 그림을 새로 지어 그리지는 않는다.

## footer에 적는 것

- 그림마다 출처(강의 이름, 작가), 라이선스, 링크
- 한국어로 바꾼 그림이 어느 것인지
- 프로젝트 수치의 출처 파일(README, docs/...)
- 코드를 어디까지 확인했는지
