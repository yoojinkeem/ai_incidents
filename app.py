from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from matplotlib import font_manager

# ---------- Setup ----------
st.set_page_config(page_title="Synthetic media incidents vs. media attention", layout="wide")
PROCESSED = Path(__file__).parent / "data" / "processed"


def setup_korean_font():
    """Use a Korean font for charts: Malgun Gothic on Windows, NanumGothic on Streamlit Cloud (packages.txt)."""
    for f in font_manager.findSystemFonts():
        if "nanum" in f.lower() or "malgun" in f.lower():
            try:
                font_manager.fontManager.addfont(f)
            except Exception:
                pass
    available = {f.name for f in font_manager.fontManager.ttflist}
    for name in ["Malgun Gothic", "NanumGothic", "AppleGothic", "Noto Sans CJK KR"]:
        if name in available:
            plt.rcParams["font.family"] = name
            break
    plt.rcParams["axes.unicode_minus"] = False


setup_korean_font()


@st.cache_data
def load_csv(name):
    return pd.read_csv(PROCESSED / name)


df = load_csv("comparison_yearly.csv")
laws_us = load_csv("us_state_election_deepfake_laws.csv")
laws_world = load_csv("global_deepfake_laws.csv")
sm_dev = load_csv("sm_developer_share.csv")


def row(year):
    return df.loc[df["year"] == year].iloc[0]


y20, y21, y24, y25 = row(2020), row(2021), row(2024), row(2025)
n = {
    "inc20": y20["sm_share_pct"], "inc24": y24["sm_share_pct"], "inc25": y25["sm_share_pct"],
    "news20": y20["sm_share_of_ai_news_pct"], "news24": y24["sm_share_of_ai_news_pct"], "news25": y25["sm_share_of_ai_news_pct"],
    "inc_g20": y25["sm_share_pct"] / y20["sm_share_pct"],
    "news_g20": y25["sm_share_of_ai_news_pct"] / y20["sm_share_of_ai_news_pct"],
    "inc_g21": y25["sm_share_pct"] / y21["sm_share_pct"],
    "news_g21": y25["sm_share_of_ai_news_pct"] / y21["sm_share_of_ai_news_pct"],
    "ai_chg": (y25["ai_per_100k"] / y24["ai_per_100k"] - 1) * 100,
    "sm_chg": (y25["sm_news_per_100k"] / y24["sm_news_per_100k"] - 1) * 100,
    "sm25": int(y25["sm_incidents"]), "tot25": int(y25["total_incidents"]),
}
n["faster"] = n["inc_g20"] / n["news_g20"]
n["news_pp"] = n["news25"] - n["news24"]

# ---------- Text in both languages ----------
T = {
    "en": {
        "title": "Is the rise in synthetic media incidents just media attention?",
        "headline": (
            "**Synthetic media's share of recorded AI incidents grew far faster than media attention to it: "
            "{inc_g20:.1f}-fold since 2020, versus {news_g20:.1f}-fold for its share of AI news. "
            "Media attention alone does not appear to explain the rise.**"
        ),
        "intro": "Synthetic media = AI-generated or AI-manipulated images, audio and video, including deepfakes.",
        "audience": "Audience: policymakers working on AI governance at the global level.",
        "asof": ("Data as of: AIID export 7 Dec 2026; GDELT news data to 31 Dec 2025; legislation trackers crawled 16 Dec 2026. "
                 "Not live: this is an analytical snapshot."),
        "m1": "Synthetic media: share of AI incidents, 2025",
        "m2": "Synthetic media: share of AI news, 2025",
        "m3": "Synthetic media incidents recorded, 2025",
        "since": "{d:+.1f} pp since 2020",
        "of": "{a} of {b}",
        "idx_h": "How fast did each share grow? (index, base year = 100)",
        "base_label": "Base year",
        "idx_inc": "Share of AI incidents (AIID)",
        "idx_news": "Share of AI news (GDELT)",
        "idx_y": "Index ({b} = 100)",
        "idx_cap": ("Each share is divided by its base-year value and multiplied by 100, so both lines start at 100 on one axis. "
                    "467 means 4.67 times the base-year level. 2021 was a low year, so it gives a larger gap. 2017–2019 have very few incidents."),
        "panels_h": "Actual shares",
        "panel_a": "Synthetic media: % of AI incidents (AIID)",
        "panel_b": "Synthetic media: % of AI news (GDELT)",
        "panels_cap": "Separate panels with separate axes: the two shares differ greatly in size, so they are not drawn on one chart.",
        "stack_h": "AI incidents per year: synthetic media vs other",
        "stack_sm": "Synthetic media incidents", "stack_other": "Other AI incidents", "stack_y": "Incidents",
        "stack_cap": "The database as a whole grew, and synthetic media took a growing slice of it. This is why shares, not counts, are compared.",
        "dev_h": "Most frequently recorded developers in synthetic media incidents",
        "dev_x": "% of synthetic media incidents",
        "dev_cap": ("Top 10 developer entries among the {n} synthetic media incidents (2017–2025). One incident can list several developers, "
                    "so shares add up to more than 100%. Generic descriptions (e.g. 'deepfake technology developers') mean the developer was not identified."),
        "find_h": "What the data shows",
        "find": """
- Synthetic media's share of recorded AI incidents rose from **{inc20:.1f}% (2020) to {inc25:.1f}% (2025)**: about half of all recorded AI incidents in 2025.
- Over the same period, its share of AI news rose only from **{news20:.1f}% to {news25:.1f}%**. Incidents grew **{inc_g20:.1f}-fold** vs. **{news_g20:.1f}-fold** for news: about **{faster:.1f} times faster**.
- Measured from 2021 (a low year), the gap is larger: **{inc_g21:.1f}-fold vs. {news_g21:.1f}-fold**. The gap opened mainly in **2021–2023**, when the incident share grew sharply while the news share barely moved.
- In 2025, synthetic media's share of AI news **fell by {news_pp_abs:.1f} percentage points** ({news24:.1f}% → {news25:.1f}%) while its share of incidents kept rising ({inc24:.1f}% → {inc25:.1f}%). AI news overall grew (AI's share of all news {ai_chg:+.1f}%) and synthetic media coverage itself fell ({sm_chg:+.1f}%).

This is **consistent with** the hypothesis that the rise in recorded synthetic media incidents is **not explained by media coverage alone**. It is a descriptive analysis, not proof of cause.
""",
        "alt_h": "An alternative explanation",
        "alt": """
The AIID records the incidents that people submit and editors accept, so its synthetic media share also reflects
**what the database pays attention to**. If submitters and editors have increasingly focused on synthetic media,
the share would rise faster than news coverage **even without more real harm**. Research on the AIID notes that some
clusters of incidents may reflect the work of particular editors rather than real prevalence (Richards et al., 2025).

Both explanations, real growth in harm and a shift in the database's own focus, predict the pattern above.
Because this analysis compares the AIID only with news coverage, it **cannot tell how much of the rise comes from each**.
An independent source collected in a different way (e.g. regulator or platform data on deepfake harms) would be needed.
""",
        "law_h": "Context: deepfake legislation",
        "law_note": "Laws are shown for **timing context only**. This analysis does not test whether laws affected incident trends.",
        "us_h": "**US state laws on election deepfakes, enacted per year**",
        "us_y": "Laws enacted",
        "us_cap": ("Source: Public Citizen, 'Tracker: State Legislation on Deepfakes in Elections' (crawled 16 Dec 2026). "
                   "Counts enacted bills, not states. 2026 is partial. The 2024 peak coincides with the US election year."),
        "world_h": "**Selected deepfake laws worldwide**",
        "status": "Status",
        "cols": {"region": "Region", "name": "Law", "status": "Status", "details": "Details", "link": "Official text"},
        "world_cap": ("Source: Scam.ai regulation tracker (crawled 16 Dec 2026), maintained by a deepfake-detection company. "
                      "3 entries from three regions checked against official texts; all matched. Covers 2023 onward only. "
                      "Law names and details are shown as published (English)."),
        "pol_h": "What this means for policymakers",
        "pol": """
- **If the rise is not explained by media coverage alone** (as the data suggests): prioritise measures that work
  **without identifying the developer**, such as disclosure duties on platforms and deployers, and provenance for authentic content.
  The developers most often recorded in synthetic media incidents are generic descriptions, not named organizations (see chart above).
- **If the rise is largely explained by attention:** invest in incident monitoring that goes beyond media reports before adopting new measures.
- **Given the alternative explanation above, do both:** act on the first, and invest in independent monitoring to confirm the trend.
""",
        "cav_h": "Caveats and method",
        "cav": """
- **Synthetic media incidents** = AIID incidents whose developer **or** description matches: deepfake / deep fake, synthetic, voice clone, face swap. Incidents dated 2016–2025.
- **News measure** = GDELT articles matching *deepfake, deepfakes, "deep fake", "synthetic media", "voice clone", "voice cloning", "face swap"*, as a share of articles matching *artificial intelligence*.
- **Shares, not counts**, on both sides: the number of articles GDELT collects changed a lot over time, and the AIID itself grew.
- **AIID coverage is uneven:** incidents come almost exclusively from English-language media reports, and geographic coverage is uneven (Richards et al., 2025). GDELT covers 65 machine-translated languages.
- **Very few incidents in 2017–2019**, so early shares are unstable. Growth is therefore measured from 2020 and 2021.
- **2025 incidents may still be being added** to the AIID.
- **GDELT collected about half its usual volume in June 2025.** Shares are unaffected because they use total articles as the denominator.
- Descriptive analysis of 9 yearly data points: no causal claims.
""",
        "data_h": "Data table",
        "src": ("Sources: AI Incident Database (incidentdatabase.ai), incident data under CC BY-SA 4.0; "
                "The GDELT Project (https://www.gdeltproject.org/); "
                "Public Citizen (citizen.org); Scam.ai regulation tracker (scam.ai); "
                "Richards, Benn & Zilka (2025), 'From Incidents to Insights', arXiv:2505.04291."),
    },
    "ko": {
        "title": "합성 미디어 AI 사고의 증가는 언론 관심 때문일까?",
        "headline": (
            "**기록된 AI 사고 중 합성 미디어의 비중은 이에 대한 언론 관심보다 훨씬 빠르게 늘었습니다. "
            "2020년 이후 사고 비중은 {inc_g20:.1f}배, AI 뉴스 중 합성 미디어 비중은 {news_g20:.1f}배 증가했습니다. "
            "언론 관심만으로는 이 증가를 설명하기 어려워 보입니다.**"
        ),
        "intro": "합성 미디어 = AI로 만들거나 조작한 이미지·음성·영상 (딥페이크 포함)",
        "audience": "대상: 글로벌 수준에서 AI 거버넌스 정책을 담당하는 정책 결정자",
        "asof": ("데이터 기준: AIID 2026년 12월 7일 스냅샷, GDELT 뉴스 데이터 2025년 12월 31일까지, 법률 추적 사이트 2026년 12월 16일 크롤링. "
                 "실시간 데이터가 아닌 분석 시점의 스냅샷입니다."),
        "m1": "AI 사고 중 합성 미디어 비중 (2025)",
        "m2": "AI 뉴스 중 합성 미디어 비중 (2025)",
        "m3": "합성 미디어 사고 수 (2025)",
        "since": "2020년 대비 {d:+.1f}%p",
        "of": "{b}건 중 {a}건",
        "idx_h": "두 비중은 얼마나 빠르게 늘었나? (지수, 기준 연도 = 100)",
        "base_label": "기준 연도",
        "idx_inc": "AI 사고 중 합성 미디어 비중 (AIID)",
        "idx_news": "AI 뉴스 중 합성 미디어 비중 (GDELT)",
        "idx_y": "지수 ({b}년 = 100)",
        "idx_cap": ("각 비중을 기준 연도 값으로 나누고 100을 곱해, 두 선 모두 하나의 세로축에서 100으로 시작합니다. "
                    "467은 기준 연도의 4.67배라는 뜻입니다. 2021년은 비중이 낮았던 해라 격차가 더 크게 나옵니다. 2017–2019년은 사고 수가 매우 적습니다."),
        "panels_h": "실제 비중",
        "panel_a": "AI 사고 중 합성 미디어 비중 (AIID, %)",
        "panel_b": "AI 뉴스 중 합성 미디어 비중 (GDELT, %)",
        "panels_cap": "두 비중은 크기가 매우 달라 한 차트에 겹쳐 그리지 않고, 각자의 세로축을 가진 두 패널로 나눴습니다.",
        "stack_h": "연도별 AI 사고 수: 합성 미디어 vs 기타",
        "stack_sm": "합성 미디어 사고", "stack_other": "기타 AI 사고", "stack_y": "사고 수",
        "stack_cap": "데이터베이스 전체가 커졌고, 그 안에서 합성 미디어의 몫도 커졌습니다. 사고 '수'가 아니라 '비중'을 비교하는 이유입니다.",
        "dev_h": "합성 미디어 사고에 가장 많이 기록된 개발자",
        "dev_x": "합성 미디어 사고 중 비중 (%)",
        "dev_cap": ("합성 미디어 사고 {n}건(2017–2025) 중 상위 10개 개발자 항목. 한 사고에 개발자가 여러 명일 수 있어 비중의 합은 100%를 넘습니다. "
                    "'deepfake technology developers' 같은 일반적인 설명은 개발자가 특정되지 않았다는 뜻입니다."),
        "find_h": "데이터가 보여주는 것",
        "find": """
- AI 사고 중 합성 미디어의 비중은 **2020년 {inc20:.1f}%에서 2025년 {inc25:.1f}%** 로 늘었습니다. 2025년에는 기록된 AI 사고의 약 **절반**이 합성 미디어와 관련되어 있습니다.
- 같은 기간 AI 뉴스 중 합성 미디어 비중은 **{news20:.1f}%에서 {news25:.1f}%** 로 늘었을 뿐입니다. 사고 비중은 **{inc_g20:.1f}배**, 뉴스 비중은 **{news_g20:.1f}배**로, 사고 비중이 약 **{faster:.1f}배 빠르게** 증가했습니다.
- 비중이 낮았던 2021년을 기준으로 하면 차이는 더 큽니다 (**{inc_g21:.1f}배 vs {news_g21:.1f}배**). 격차는 주로 **2021–2023년**에 벌어졌습니다. 이 기간 사고 비중은 크게 늘었지만 뉴스 비중은 거의 변하지 않았습니다.
- **2025년**에는 AI 뉴스 중 합성 미디어 비중이 **{news_pp_abs:.1f}%p 줄었지만** ({news24:.1f}% → {news25:.1f}%), 사고 비중은 계속 늘었습니다 ({inc24:.1f}% → {inc25:.1f}%). AI 뉴스 전체가 늘어난 데다(전체 뉴스 중 AI 비중 {ai_chg:+.1f}%) 합성 미디어 뉴스 자체도 줄었기 때문입니다 ({sm_chg:+.1f}%).

이 결과는 **"기록된 합성 미디어 사고의 증가는 언론 관심만으로는 설명되지 않는다"는 가설과 부합합니다.** 단, 기술적(記述的) 분석이며 인과관계를 증명하지는 않습니다.
""",
        "alt_h": "대안적 설명",
        "alt": """
AIID는 사람들이 제보하고 편집자가 받아들인 사고를 기록합니다. 따라서 AIID의 합성 미디어 비중은 **데이터베이스가 무엇에 주목하는지**도 반영합니다.
제보자와 편집자가 점점 합성 미디어 사례에 더 주목하게 되었다면, **실제 피해가 늘지 않았더라도** 이 비중은 뉴스보다 빠르게 늘 수 있습니다.
AIID에 관한 연구도 일부 사고 군집이 실제 발생 빈도보다는 특정 편집자들의 작업을 반영할 수 있다고 지적합니다 (Richards et al., 2025).

실제 피해의 증가와 데이터베이스 관심의 변화, **두 설명 모두 위의 결과를 만들어낼 수 있습니다.**
이번 분석은 AIID를 뉴스 데이터와만 비교했기 때문에, 증가 중 얼마가 어느 쪽 때문인지 **구분할 수 없습니다.**
이를 구분하려면 규제 기관이나 플랫폼의 딥페이크 피해 통계처럼 다른 방식으로 수집된 독립적인 자료가 필요합니다.
""",
        "law_h": "맥락: 딥페이크 관련 법률",
        "law_note": "법률 데이터는 **시점 맥락**으로만 보여줍니다. 법률이 사고 추이에 영향을 주었는지는 검증하지 않았습니다.",
        "us_h": "**미국 주(州)별 선거 딥페이크 법안 제정 수 (연도별)**",
        "us_y": "제정 법안 수",
        "us_cap": ("출처: Public Citizen, 'State Legislation on Deepfakes in Elections' 추적표 (2026년 12월 16일 크롤링). "
                   "주의 수가 아니라 제정된 법안 수입니다. 2026년은 진행 중인 해입니다. 2024년 정점은 미국 대선이 있던 해와 겹칩니다."),
        "world_h": "**세계 주요 딥페이크 관련 법률**",
        "status": "상태",
        "cols": {"region": "지역", "name": "법률", "status": "상태", "details": "세부사항", "link": "공식 원문"},
        "world_cap": ("출처: Scam.ai 규제 추적 페이지 (2026년 12월 16일 크롤링), 딥페이크 탐지 기업이 운영. "
                      "서로 다른 세 지역의 법률 3건을 공식 원문과 대조했고 모두 일치했습니다. 2023년 이후만 포함합니다. "
                      "법률 이름과 세부사항은 원문(영어) 그대로 표시합니다."),
        "pol_h": "정책 결정자에게 주는 시사점",
        "pol": """
- **증가가 언론 관심만으로 설명되지 않는다면** (데이터가 시사하는 바): **개발자를 특정하지 않아도 작동하는 대책**을 우선해야 합니다.
  예를 들어 플랫폼·배포자의 공개 의무, 진본 콘텐츠의 출처 표시 등입니다. 합성 미디어 사고에 가장 많이 기록된 개발자는 특정 기업이 아니라 일반적인 설명이기 때문입니다 (위 차트 참고).
- **증가가 주로 언론 관심 때문이라면:** 새로운 대책에 앞서, 언론 보도에 의존하지 않는 사고 모니터링에 투자해야 합니다.
- **위의 대안적 설명을 고려하면, 두 가지를 함께:** 첫 번째 대책을 추진하면서, 독립적인 모니터링으로 추세를 확인해야 합니다.
""",
        "cav_h": "한계와 방법",
        "cav": """
- **합성 미디어 사고** = 개발자 **또는** 사고 설명에 다음 키워드가 있는 AIID 사고: deepfake / deep fake, synthetic, voice clone, face swap. 2016–2025년 사고.
- **뉴스 지표** = GDELT에서 *deepfake, deepfakes, "deep fake", "synthetic media", "voice clone", "voice cloning", "face swap"* 과 일치하는 기사가 *artificial intelligence* 와 일치하는 기사 중 차지하는 비중.
- 양쪽 모두 **건수가 아닌 비중**을 사용: GDELT의 수집 기사 수가 해마다 크게 달라졌고, AIID 자체도 커졌기 때문입니다.
- **AIID의 수집 범위가 고르지 않음:** 사고 기록이 거의 전부 영어 언론 보도에 기반하고, 지역별 범위가 고르지 않습니다 (Richards et al., 2025). GDELT는 65개 언어를 기계 번역해 수집합니다.
- **2017–2019년은 사고 수가 매우 적어** 비중이 불안정합니다. 그래서 증가 배수는 2020년과 2021년을 기준으로 계산했습니다.
- **2025년 사고는 아직 추가되고 있을 수 있습니다.**
- **2025년 6월에는 GDELT 수집량이 평소의 절반 정도였습니다.** 비중은 같은 분모로 나누므로 영향을 받지 않습니다.
- 연도별 데이터 9개를 사용한 기술적 분석으로, 인과관계를 주장하지 않습니다.
""",
        "data_h": "데이터 표",
        "src": ("출처: AI Incident Database (incidentdatabase.ai), 사고 데이터 CC BY-SA 4.0; "
                "The GDELT Project (https://www.gdeltproject.org/); "
                "Public Citizen (citizen.org); Scam.ai 규제 추적 페이지 (scam.ai); "
                "Richards, Benn & Zilka (2025), 'From Incidents to Insights', arXiv:2505.04291."),
    },
}

# ---------- Language toggle ----------
left, right = st.columns([4, 1])
with right:
    choice = st.radio("Language / 언어", ["한국어", "English"], horizontal=True, label_visibility="collapsed")
lang = "ko" if choice == "한국어" else "en"
t = T[lang]
fmt = {**n, "news_pp_abs": abs(n["news_pp"])}

# ---------- Headline ----------
with left:
    st.title(t["title"])
st.markdown(t["headline"].format(**fmt))
st.caption(t["intro"])
st.caption(t["audience"])
st.caption(t["asof"])

# ---------- Key numbers ----------
c1, c2, c3 = st.columns(3)
c1.metric(t["m1"], f"{n['inc25']:.1f}%", t["since"].format(d=n["inc25"] - n["inc20"]))
c2.metric(t["m2"], f"{n['news25']:.1f}%", t["since"].format(d=n["news25"] - n["news20"]))
c3.metric(t["m3"], t["of"].format(a=n["sm25"], b=n["tot25"]))

# ---------- Chart 1: indexed growth ----------
st.subheader(t["idx_h"])
base = st.radio(t["base_label"], [2020, 2021], horizontal=True)
base_row = row(base)
inc_idx = df["sm_share_pct"] / base_row["sm_share_pct"] * 100
news_idx = df["sm_share_of_ai_news_pct"] / base_row["sm_share_of_ai_news_pct"] * 100

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(df["year"], inc_idx, marker="o", color="tab:blue", label=t["idx_inc"])
ax.plot(df["year"], news_idx, marker="s", color="tab:orange", label=t["idx_news"])
ax.axhline(100, color="gray", linewidth=0.8, linestyle="--")
for series, color in [(inc_idx, "tab:blue"), (news_idx, "tab:orange")]:
    ax.annotate(f"{series.iloc[-1]:.0f}", (df["year"].iloc[-1], series.iloc[-1]),
                xytext=(6, 0), textcoords="offset points", va="center", color=color)
ax.set_ylabel(t["idx_y"].format(b=base))
ax.set_xticks(df["year"])
ax.legend(loc="upper left")
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)
st.caption(t["idx_cap"])

# ---------- Findings ----------
st.subheader(t["find_h"])
st.markdown(t["find"].format(**fmt))

# ---------- Chart 2: actual shares, two panels ----------
st.subheader(t["panels_h"])
pa, pb = st.columns(2)
for col, values, title, color, marker in [
    (pa, df["sm_share_pct"], t["panel_a"], "tab:blue", "o"),
    (pb, df["sm_share_of_ai_news_pct"], t["panel_b"], "tab:orange", "s"),
]:
    with col:
        f, a = plt.subplots(figsize=(6, 3.5))
        a.plot(df["year"], values, marker=marker, color=color)
        a.set_title(title, fontsize=11)
        a.set_ylim(bottom=0)
        a.set_xticks(df["year"])
        a.tick_params(axis="x", rotation=45)
        plt.tight_layout()
        st.pyplot(f)
        plt.close(f)
st.caption(t["panels_cap"])

# ---------- Chart 3: incidents per year ----------
st.subheader(t["stack_h"])
other = df["total_incidents"] - df["sm_incidents"]
fig3, ax3 = plt.subplots(figsize=(10, 3.5))
years = df["year"].astype(str)
ax3.bar(years, df["sm_incidents"], color="tab:blue", label=t["stack_sm"])
ax3.bar(years, other, bottom=df["sm_incidents"], color="lightgray", label=t["stack_other"])
ax3.set_ylabel(t["stack_y"])
ax3.legend(loc="upper left")
plt.tight_layout()
st.pyplot(fig3)
plt.close(fig3)
st.caption(t["stack_cap"])

# ---------- Alternative explanation ----------
st.subheader(t["alt_h"])
st.markdown(t["alt"])

# ---------- Chart 4: developers ----------
st.subheader(t["dev_h"])
top10 = sm_dev.head(10).iloc[::-1]
fig4, ax4 = plt.subplots(figsize=(10, 4.5))
ax4.barh(top10["developer"], top10["share_of_sm_incidents_pct"], color="tab:blue")
ax4.set_xlabel(t["dev_x"])
plt.tight_layout()
st.pyplot(fig4)
plt.close(fig4)
st.caption(t["dev_cap"].format(n=int(df["sm_incidents"].sum())))

# ---------- Implication ----------
st.subheader(t["pol_h"])
st.markdown(t["pol"])

# ---------- Legislation context ----------
st.subheader(t["law_h"])
st.markdown(t["law_note"])

st.markdown(t["us_h"])
fig2, ax = plt.subplots(figsize=(10, 3))
ax.bar(laws_us["year"].astype(str), laws_us["us_state_election_laws"], color="tab:gray")
ax.set_ylabel(t["us_y"])
plt.tight_layout()
st.pyplot(fig2)
plt.close(fig2)
st.caption(t["us_cap"])

st.markdown(t["world_h"])
statuses = sorted(laws_world["status"].dropna().unique())
picked = st.multiselect(t["status"], statuses, default=statuses)
shown = laws_world.loc[laws_world["status"].isin(picked), ["region", "name", "status", "details", "link"]]
cols = t["cols"]
st.dataframe(
    shown.rename(columns={k: v for k, v in cols.items() if k != "link"}),
    hide_index=True,
    column_config={"link": st.column_config.LinkColumn(cols["link"])},
)
st.caption(t["world_cap"])

# ---------- Caveats, data, sources ----------
with st.expander(t["cav_h"]):
    st.markdown(t["cav"])

with st.expander(t["data_h"]):
    st.dataframe(df.round(2), hide_index=True)

st.caption(t["src"])
