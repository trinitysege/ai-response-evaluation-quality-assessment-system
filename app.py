import json
from pathlib import Path
import pandas as pd
import streamlit as st
from response_eval.scoring import score_winner

ROOT=Path(__file__).parent
RUBRIC=json.loads((ROOT/"config/rubric.json").read_text())
TASKS=pd.read_csv(ROOT/"data/input/sample_responses.csv").fillna("").to_dict("records")
CRITERIA=RUBRIC["criteria"]
st.set_page_config(page_title="AI Response Review Lab",page_icon="⚖️",layout="wide")
st.title("⚖️ AI Response Review Lab")
st.caption("Interactive human-in-the-loop response rating, rubric scoring and A/B comparison")
with st.sidebar:
 st.header("Reviewer workflow")
 st.markdown("1. Read prompt and reference\n2. Compare A and B\n3. Score rubric dimensions\n4. Explain preference\n5. Export review")
 st.info("Scores are human judgments summarized by weighted arithmetic—not an automated truth detector.")
i=st.selectbox("Sample task",range(len(TASKS)),format_func=lambda i:f"{TASKS[i]['task_id']} — {TASKS[i]['prompt'][:65]}")
t=TASKS[i]
st.markdown("### Prompt");st.info(t["prompt"])
st.markdown("### Reference answer");st.write(t["reference_answer"])
a,b=st.columns(2)
with a: st.subheader("Response A");st.write(t["response_a"])
with b: st.subheader("Response B");st.write(t["response_b"])
st.header("Score rubric (1 = poor, 5 = excellent)")
scores={};cols=st.columns(2)
for n,c in enumerate(CRITERIA):
 with cols[n%2]:
  st.markdown(f"**{c['name'].replace('_',' ').title()}** · weight {c['weight']}")
  scores["a_"+c["name"]]=st.slider("A rating",1,5,3,key="a"+c["name"])
  scores["b_"+c["name"]]=st.slider("B rating",1,5,3,key="b"+c["name"])
sa=round(sum(scores["a_"+c["name"]]*float(c["weight"]) for c in CRITERIA),3)
sb=round(sum(scores["b_"+c["name"]]*float(c["weight"]) for c in CRITERIA),3)
winner=score_winner(sa,sb,float(RUBRIC.get("tie_threshold",0.15)))
x,y,z=st.columns(3);x.metric("A weighted score",f"{sa:.2f}/5");y.metric("B weighted score",f"{sb:.2f}/5");z.metric("Score outcome",winner)
pref=st.radio("Overall preference",["A","B","TIE"],horizontal=True)
reason=st.text_area("Evidence / rationale");reviewer=st.text_input("Reviewer ID","demo-reviewer")
fa=st.text_area("A strengths or issues");fb=st.text_area("B strengths or issues")
row={"task_id":t["task_id"],"reviewer_id":reviewer,"preferred_response":pref,"preference_reason":reason,"score_outcome":winner,"score_a":sa,"score_b":sb,"a_feedback":fa,"b_feedback":fb,**scores}
st.download_button("Download evaluation CSV",pd.DataFrame([row]).to_csv(index=False).encode(),"response_evaluation.csv","text/csv",use_container_width=True)
st.caption("Weighted scores summarize rubric ratings. They do not independently establish factual correctness or safety.")
