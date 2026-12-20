# Is the rise in synthetic media incidents just media attention?
# 합성 미디어 AI 사고의 증가는 언론 관심 때문일까?

**[English](#english)** · **[한국어](#한국어)**

**Live dashboard / 대시보드:** _[add your Streamlit link here]_ (English / 한국어)

---

<a id="english"></a>

## English

A data analysis of recorded AI incidents and global news coverage, with an interactive dashboard in English and Korean.

### Question

Synthetic media (AI-generated or AI-manipulated images, audio and video, including deepfakes) now accounts for a fast-growing share of recorded AI incidents. Is that rise real, or does it mostly reflect more media attention to the topic?

**Hypothesis:** the rise in recorded synthetic media incidents is not explained by media coverage alone.

**Audience:** policymakers working on AI governance at the global level.

### Headline finding

Synthetic media's share of recorded AI incidents grew far faster than media attention to it: **4.7-fold since 2020**, versus **1.3-fold** for its share of AI news.

- Its share of recorded AI incidents rose from **10.9% (2020) to 50.7% (2025)**, about half of all recorded AI incidents in 2025.
- Its share of AI news rose only from **1.6% to 2.1%** over the same period.
- The gap opened mainly in **2021–2023**. In 2025, its share of AI news fell while its share of incidents kept rising.

This is consistent with the hypothesis. It is a descriptive analysis, not proof of cause.

**Alternative explanation:** the AI Incident Database records what people submit and editors accept, so a shift in the database's own focus could produce the same pattern without more real harm. This analysis cannot separate the two.

### What it means for policymakers

- If the rise is not explained by media coverage alone: prioritise measures that work **without identifying the developer** (disclosure duties on platforms and deployers, provenance for authentic content). The developers most often recorded in synthetic media incidents are generic descriptions, not named organizations.
- Given the alternative explanation, also invest in **independent incident monitoring** that goes beyond media reports, to confirm the trend.

### Data

| Source | What | How |
|---|---|---|
| [AI Incident Database (AIID)](https://incidentdatabase.ai/research/snapshots/) | 1,443 incidents dated 2016–2025 (snapshot of 7 Dec 2026) | Excel export |
| [GDELT DOC 2.0 API](https://www.gdeltproject.org/) | Daily counts of news articles by keyword, plus total articles monitored, 2017–2025 | Open API |
| [Public Citizen](https://www.citizen.org/article/tracker-legislation-on-deepfakes-in-elections/) | US state laws on election deepfakes | Web crawling (robots.txt checked, crawl-delay respected) |
| [Scam.ai regulation tracker](https://scam.ai/resources/regulation) | 20 deepfake laws worldwide, 2023 onward | Web crawling (vendor source; 3 entries verified against official texts) |

### Method

1. **Define synthetic media incidents** with a keyword pattern (`deep ?fake | synthetic | voice clon | face ?swap`) applied to the developer **or** description field, with a manual review of borderline cases. → 470 incidents.
2. **Measure media attention** as synthetic media articles divided by AI articles in GDELT.
3. **Compare shares, not counts, on both sides**, because GDELT's collected volume changed a lot over time and the AIID itself grew.
4. **Compare growth** with both shares indexed to a base year (2020, with 2021 as a sensitivity check). Early years have very few incidents.
5. **Add legislation** as timing context only (not tested as a cause).

Full decision log: [`DATA_NOTES.md`](DATA_NOTES.md).

### Limitations

- AIID incidents come almost exclusively from English-language media reports, and geographic coverage is uneven ([Richards et al., 2025](https://arxiv.org/abs/2505.04291)).
- Very few incidents in 2017–2019, so early shares are unstable.
- 2025 incidents may still be being added to the AIID.
- Keyword-based definitions on both sides can miss cases or include false matches.
- Nine yearly data points: descriptive only, no causal claims.

### Repository structure

```
LICENSE                     MIT License (code)
app.py                      Streamlit dashboard (English / Korean)
requirements.txt            Python packages
packages.txt                Korean font for the online dashboard
DATA_NOTES.md               Decisions and checks, step by step
notebooks/
  ai_incidents_ko.ipynb     Full analysis (Korean)
data/processed/             Final tables used by the dashboard
```

Raw data is not included. To reproduce: download the AIID Excel export (link above) into `data/raw/aiid/2026-12-07/`, then run the notebook. GDELT data and crawled pages are fetched and saved automatically on first run.

### Run the dashboard locally

```
pip install -r requirements.txt
streamlit run app.py
```

### License and attribution

- **Code** (`app.py`, notebook code): MIT License, see [`LICENSE`](LICENSE).
- **Data derived from the AI Incident Database** (`data/processed/`): [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), the same license as the [AIID's incident data](https://incidentdatabase.ai/terms-of-use/). Source: AI Incident Database, Responsible AI Collaborative, snapshot of 7 Dec 2026.
- **News data:** [The GDELT Project](https://www.gdeltproject.org/).
- **Legislation data:** facts (law names, regions, statuses, years, links to official texts) collected from [Public Citizen](https://www.citizen.org/article/tracker-legislation-on-deepfakes-in-elections/) and [Scam.ai](https://scam.ai/resources/regulation). Their own descriptive text is not republished.

### Next steps (v2)

- Scheduled data refresh (e.g. GitHub Actions), turning the dashboard into a monitor
- An independent source (regulator or platform data) to separate real growth from database focus
- AIID entry dates vs incident dates (recording lag)
- Comparison with the OECD AI Incidents and Hazards Monitor
- LLM-based incident classification, evaluated against hand-labelled examples

---

<a id="한국어"></a>

## 한국어

기록된 AI 사고 데이터와 전 세계 뉴스 데이터를 분석한 프로젝트입니다. 영어와 한국어로 볼 수 있는 대시보드를 함께 제공합니다.

### 질문

**합성 미디어**(AI로 만들거나 조작한 이미지·음성·영상, 딥페이크 포함)는 기록된 AI 사고에서 빠르게 늘어나는 비중을 차지하고 있습니다. 이 증가는 실제 피해가 늘어서일까요, 아니면 언론이 이 주제를 더 많이 다뤄서일까요?

**가설:** 기록된 합성 미디어 사고의 증가는 언론 관심만으로는 설명되지 않는다.

**대상:** 글로벌 수준에서 AI 거버넌스 정책을 담당하는 정책 결정자

### 핵심 결과

기록된 AI 사고 중 합성 미디어의 비중은 이에 대한 언론 관심보다 훨씬 빠르게 늘었습니다. **2020년 이후 사고 비중은 4.7배**, AI 뉴스 중 합성 미디어 비중은 **1.3배** 증가했습니다.

- AI 사고 중 합성 미디어 비중은 **2020년 10.9%에서 2025년 50.7%** 로 늘었습니다. 2025년에는 기록된 AI 사고의 약 절반이 합성 미디어와 관련되어 있습니다.
- 같은 기간 AI 뉴스 중 합성 미디어 비중은 **1.6%에서 2.1%** 로 늘었을 뿐입니다.
- 격차는 주로 **2021–2023년**에 벌어졌습니다. 2025년에는 AI 뉴스 중 합성 미디어 비중이 줄었지만, 사고 비중은 계속 늘었습니다.

이 결과는 가설과 부합합니다. 단, 기술적(記述的) 분석이며 인과관계를 증명하지는 않습니다.

**대안적 설명:** AI 사고 데이터베이스(AIID)는 사람들이 제보하고 편집자가 받아들인 사고를 기록합니다. 따라서 데이터베이스 자체가 합성 미디어에 더 주목하게 되었다면, 실제 피해가 늘지 않았더라도 같은 결과가 나올 수 있습니다. 이번 분석으로는 두 설명을 구분할 수 없습니다.

### 정책 결정자에게 주는 시사점

- 증가가 언론 관심만으로 설명되지 않는다면: **개발자를 특정하지 않아도 작동하는 대책**(플랫폼·배포자의 공개 의무, 진본 콘텐츠의 출처 표시 등)을 우선해야 합니다. 합성 미디어 사고에 가장 많이 기록된 개발자는 특정 기업이 아니라 일반적인 설명이기 때문입니다.
- 대안적 설명을 고려하면, 동시에 언론 보도에 의존하지 않는 **독립적인 사고 모니터링**에 투자해 추세를 확인해야 합니다.

### 데이터

| 출처 | 내용 | 수집 방법 |
|---|---|---|
| [AI Incident Database (AIID)](https://incidentdatabase.ai/research/snapshots/) | 2016–2025년 사고 1,443건 (2026년 12월 7일 스냅샷) | 엑셀 내보내기 |
| [GDELT DOC 2.0 API](https://www.gdeltproject.org/) | 키워드별 일일 뉴스 기사 수와 전체 수집 기사 수, 2017–2025년 | Open API |
| [Public Citizen](https://www.citizen.org/article/tracker-legislation-on-deepfakes-in-elections/) | 미국 주(州)별 선거 딥페이크 법안 | 웹 크롤링 (robots.txt 확인, 요청 간격 준수) |
| [Scam.ai 규제 추적 페이지](https://scam.ai/resources/regulation) | 세계 딥페이크 관련 법률 20건, 2023년 이후 | 웹 크롤링 (기업 운영 자료, 3건을 공식 원문과 대조 확인) |

### 분석 방법

1. **합성 미디어 사고 정의:** 키워드 패턴(`deep ?fake | synthetic | voice clon | face ?swap`)을 개발자 **또는** 사고 설명 열에 적용하고, 경계 사례는 직접 읽어 확인했습니다. → 470건
2. **언론 관심도 측정:** GDELT에서 합성 미디어 관련 기사 수를 AI 관련 기사 수로 나눈 비중
3. **양쪽 모두 건수가 아닌 비중으로 비교:** GDELT의 수집 기사 수가 해마다 크게 달라졌고, AIID 자체도 커졌기 때문입니다.
4. **증가 속도 비교:** 두 비중을 기준 연도 = 100인 지수로 바꿔 비교합니다 (2020년 기준, 2021년 기준으로도 확인). 초기 연도는 사고 수가 매우 적습니다.
5. **법률 데이터:** 시점 맥락으로만 활용합니다 (원인으로 검증하지 않음).

모든 결정 사항과 점검 내용: [`DATA_NOTES.md`](DATA_NOTES.md#한국어)

### 한계

- AIID의 사고 기록은 거의 전부 영어 언론 보도에 기반하고, 지역별 범위가 고르지 않습니다 ([Richards et al., 2025](https://arxiv.org/abs/2505.04291)).
- 2017–2019년은 사고 수가 매우 적어 비중이 불안정합니다.
- 2025년 사고는 아직 AIID에 추가되고 있을 수 있습니다.
- 양쪽 모두 키워드 기반 정의이므로 일부 사례를 놓치거나 잘못 포함할 수 있습니다.
- 연도별 데이터 9개를 사용한 기술적 분석으로, 인과관계를 주장하지 않습니다.

### 폴더 구조

```
LICENSE                     MIT 라이선스 (코드)
app.py                      Streamlit 대시보드 (영어 / 한국어)
requirements.txt            필요한 Python 패키지
packages.txt                온라인 대시보드용 한글 글꼴
DATA_NOTES.md               단계별 결정 사항과 점검 기록
notebooks/
  ai_incidents_ko.ipynb     전체 분석 노트북 (한국어)
data/processed/             대시보드가 사용하는 최종 데이터
```

원본 데이터는 포함하지 않았습니다. 재현하려면 위 링크에서 AIID 엑셀 파일을 내려받아 `data/raw/aiid/2026-12-07/`에 넣고 노트북을 실행하세요. GDELT 데이터와 크롤링 페이지는 처음 실행할 때 자동으로 받아 저장합니다.

### 대시보드 실행 방법

```
pip install -r requirements.txt
streamlit run app.py
```

### 라이선스와 출처 표시

- **코드** (`app.py`, 노트북 코드): MIT 라이선스, [`LICENSE`](LICENSE) 참고.
- **AI Incident Database에서 파생된 데이터** (`data/processed/`): 원본 [AIID 사고 데이터](https://incidentdatabase.ai/terms-of-use/)와 같은 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.ko). 출처: AI Incident Database, Responsible AI Collaborative, 2026년 12월 7일 스냅샷.
- **뉴스 데이터:** [The GDELT Project](https://www.gdeltproject.org/).
- **법률 데이터:** [Public Citizen](https://www.citizen.org/article/tracker-legislation-on-deepfakes-in-elections/)과 [Scam.ai](https://scam.ai/resources/regulation)에서 수집한 사실 정보(법률 이름, 지역, 상태, 연도, 공식 원문 링크). 해당 사이트가 직접 작성한 설명문은 다시 게시하지 않았습니다.

### 다음 단계 (v2)

- 데이터 정기 자동 갱신 (예: GitHub Actions) → 대시보드를 모니터로 발전
- 규제 기관·플랫폼 자료 등 독립적인 출처로 실제 증가와 데이터베이스 관심 변화 구분
- AIID 사고 발생일과 등록일 비교 (기록 지연)
- OECD AI 사고·위해 모니터와 비교
- 사람이 직접 분류한 평가용 데이터로 검증하는 LLM 기반 사고 분류

---

*Data analytics bootcamp project, December 2026. Code review and restructuring were done with the help of an AI assistant (Claude).*
*데이터 분석 부트캠프 프로젝트, 2026년 12월. 코드 리뷰와 구조 정리에 AI 도구(Claude)를 활용했습니다.*
