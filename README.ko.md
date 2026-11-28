<div align="center">

# business-review

**사업 아이디어를 투자심사 관점에서 검토해 주는 Claude 스킬**

시장을 조사하고, 12개 항목으로 채점하고, Go / 조건부 / No-go 판정을 내린 뒤<br>
깔끔한 HTML 또는 PDF 보고서로 만듭니다. 한국어와 영어를 지원합니다.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-blue.svg)
![Languages](https://img.shields.io/badge/report-English%20%7C%20한국어-lightgrey.svg)

[English](README.md) | **한국어**

<img src="docs/preview-ko.png" alt="예시 보고서" width="720">

</div>

## 왜 만들었나

아이디어에 대한 피드백은 대부분 응원입니다. 이 스킬은 반대 일을 합니다. 시간과 돈을 쓰기 전에 틀린 가정을 찾아냅니다.

- **기억이 아니라 검색으로 확인합니다.** 경쟁사, 가격, 수요 신호를 검토 시점에 조사하고 출처와 확인일을 보고서에 남깁니다.
- **가장 약한 고리로 판단합니다.** 평균 점수가 높아도 수요 증거가 없거나 첫 고객을 데려올 경로가 없으면 통과하지 못합니다.
- **사실과 가정을 구분합니다.** 모든 점수에 사실 / 추정 / 가정 등급이 붙습니다.
- **목표에 맞춰 봅니다.** 월 100만 원 부수입이 목표인 사업에 투자 유치용 시장 규모 기준을 적용하지 않습니다.
- **판정에서 끝나지 않습니다.** 90일 실행 계획, 사업 운영 준비 체크리스트, 중단 기준까지 담습니다.

## 결과물

외부 리소스가 없는 단일 HTML 파일이며, 원하면 A4 PDF로 변환합니다.

| # | 섹션 | 내용 |
|---|---|---|
| 1 | 판정 | Go / 조건부 / No-go, 이유, 가장 강한 근거, 가장 큰 위험 |
| 2 | 스코어카드 | 12개 항목 1~5점, 항목마다 근거와 근거 등급 |
| 3 | 경쟁 지형 | 직접·간접 경쟁, 무료 대안, 현상 유지 |
| 4 | 시장 크기 | 보수·기준·낙관 세 가지로 본 bottom-up 계산 |
| 5 | 수익성 | 가격 가설, 손익분기, 초기 비용과 고정비, 12개월 전망, 민감도 |
| 6 | 가장 위험한 가정 | 가정 3개와 각각의 1~2주짜리 검증 실험, 통과·중단 기준 |
| 7 | 실행 계획 | 첫 버전 범위, 90일 계획, 첫 고객 확보, 지표 |
| 8 | 사업 운영 준비 | 사업자·신고, 겸업·지식재산, 결제·세금, 약관, 운영, 외부 의존 |
| 9 | 리스크 | 가능성, 영향, 대응 |
| 10 | 중단 기준 | "N주 안에 X가 안 되면 접는다" |
| 11 | 출처 | 번호, URL, 확인일 |

**심사 항목 12개:** 문제, 고객, 시장 크기·성장, 타이밍, 경쟁·차별화, 방어력, 수익 모델, 단위 경제성, 유통, 실행 적합성, 법·규제·제약, 리스크·하방.

## 예시 보고서

직장인이 부업으로 많이 고려하는 무인 아이스크림 할인점 창업을 정식 검토한 결과입니다. 신규 출점은 No-go로 판정했고, 살릴 수 있는 변형으로 기존 점포 인수를 제시합니다.

- 한국어: [PDF](examples/business-review-unmanned-ice-cream-store-20261129-ko.pdf) · [HTML](examples/business-review-unmanned-ice-cream-store-20261129-ko.html)
- 영어: [PDF](examples/business-review-unmanned-ice-cream-store-20261129-en.pdf) · [HTML](examples/business-review-unmanned-ice-cream-store-20261129-en.html)

예시의 목표 금액과 자본은 설명을 위해 가정한 값이고, 시장 자료는 보고서 끝의 출처에서 2026-11-29에 확인한 것입니다.

## 설치

### Claude Code (플러그인, 권장)

Claude Code 세션 안에서 한 줄로 설치합니다.

```
/plugin install business-review --marketplace spro1/business-review-skill
```

이 한 줄 설치는 Claude Code 2.1.275 이상에서 동작합니다. 그 이전 버전이거나 셸에서 설치하려면 두 단계로 합니다.

```bash
claude plugin marketplace add spro1/business-review-skill
claude plugin install business-review@business-review-skill
```

나중에 업데이트할 때는 `claude plugin marketplace update business-review-skill`을 실행합니다.

### Claude Code (직접 복사)

```bash
git clone https://github.com/spro1/business-review-skill.git
mkdir -p ~/.claude/skills
cp -r business-review-skill/business-review ~/.claude/skills/
```

한 프로젝트에서만 쓰려면 `<프로젝트>/.claude/skills/` 아래에 복사합니다.

### Claude 앱

`business-review` 폴더를 zip으로 압축해 스킬로 업로드합니다.

### 필요한 것

- 웹 검색이 켜져 있어야 합니다. 검토가 현재 시장 자료에 의존합니다.
- PDF로 받으려면 아래 중 하나가 필요합니다.

```bash
pip install playwright && playwright install chromium
# 또는
pip install weasyprint
```

## 사용법

아이디어를 평소 말투로 설명하면 됩니다. 스킬 이름을 부르지 않아도 알아서 동작합니다.

**아이템 하나를 정식 검토**

```
쿠버네티스 자격증 실습 환경을 로컬에 만들어 주는 도구를 유료로 팔려고 해.
재직 중 부수입이 목표고 주 10시간 쓸 수 있어. 사업성 검토해서 PDF로 뽑아줘.
```

**여러 아이템을 빠르게 비교**

```
1인 개발자가 하기에 셋 중 뭐가 제일 나을까?
(1) ... (2) ... (3) ...
```

**영어 보고서로 받기**

```
이 아이템 검토해서 영어 보고서로 만들어줘: ...
```

**한 번 검토해서 두 언어로 받기**

```
이 아이템 검토하고 보고서를 한국어랑 영어 둘 다 만들어줘.
```

말하지 않은 것이 있으면 스킬이 네 가지를 묻습니다: 아이템, 목표 수준, 투입 자원(사업을 운영할 나라 포함), 검토 깊이. 답할 수 없는 상황이면 가정을 세워 진행하고 그 가정을 보고서에 적습니다.

### 보고서를 직접 PDF로 변환하기

```bash
python business-review/scripts/render_pdf.py report.html report.pdf
```

리눅스에서 한글이 네모로 나오면 한글 폰트를 설치합니다: `apt install fonts-noto-cjk`

## 동작 방식

1. **조건 확정.** 아이템, 목표, 자원, 깊이.
2. **조사.** 경쟁사와 대체재, 수요 증거, 시장 크기, 가격 벤치마크, 운영 요건.
3. **채점.** 12개 항목, 근거마다 사실 / 추정 / 가정 등급.
4. **판정.** 평균이 아니라 가장 약한 고리로.
5. **계획.** 12개월 수치, 90일 계획, 준비 체크리스트, 리스크, 중단 기준.
6. **보고서.** HTML 템플릿을 채우고, 요청하면 PDF로 변환.

1인 부업, 오픈소스, 양면 플랫폼, 투자 유치 목표에는 각각 다른 보정 기준을 적용합니다.

## 저장소 구성

```
.claude-plugin/marketplace.json      # Claude Code에서 플러그인으로 설치할 수 있게 하는 파일
examples/                            # 예시 보고서 (한·영, HTML과 PDF)
business-review/
├── SKILL.md                         # 스킬 본문 (영문)
├── assets/
│   ├── report-template.en.html      # 영문 보고서 템플릿
│   └── report-template.ko.html      # 한글 보고서 템플릿
└── scripts/
    └── render_pdf.py                # HTML → A4 PDF
```

## 고쳐 쓰기

- **심사 항목과 판정 규칙**은 `SKILL.md`의 3·4절에 있습니다.
- **보고서 디자인**은 두 템플릿에 있습니다. 색은 각 파일 맨 위의 CSS 변수입니다.
- **다른 언어 추가:** `report-template.en.html`을 복사해 라벨을 번역하고 `SKILL.md`의 Language 절에 추가합니다.

## 한계

- 보고서는 공개 자료 조사에 기반한 검토이며 투자·법률·세무 자문이 아닙니다.
- 시장 수치는 검토한 날 기준입니다. 찾지 못한 정보는 "확인 불가"로 표시됩니다.
- 사업자 등록, 세금, 겸업 규정은 나라마다 다릅니다. 스킬은 이를 조사하고 전문가 확인이 필요한 부분을 표시할 뿐, 판단을 내리지 않습니다.

## 기여

이슈와 풀 리퀘스트를 환영합니다. 새 보고서 언어와 나라별 운영 준비 항목은 특히 반갑습니다.

## 라이선스

[MIT](LICENSE)
