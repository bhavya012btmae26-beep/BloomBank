from datetime import date

import streamlit as st

import db
import rules
db.create_tables()

st.title("🌸 BloomBank")

st.header("Add a goal")
with st.form("goal_form", clear_on_submit=True):
    name = st.text_input("Goal name")
    target = st.number_input("Target amount (₹)", min_value=0.0, step=500.0)
    deadline = st.date_input("Deadline", min_value=date.today())
    if st.form_submit_button("Add goal"):
        target_paise = round(target * 100)
        if not name.strip() or target_paise <= 0:
            st.error("Enter a name and an amount above zero.")
        else:
            db.add_goal(name.strip(), target_paise, deadline.isoformat())
            st.success("Goal added!")

st.header("Add savings")
goal_names = {goal["id"]: goal["name"] for goal in db.get_goals()}

if not goal_names:
    st.info("Add a goal first.")
else:
    with st.form("savings_form", clear_on_submit=True):
        goal_id = st.selectbox("Goal", list(goal_names), format_func=goal_names.get)
        amount = st.number_input("Amount saved (₹)", min_value=0.0, step=100.0)
        note = st.text_input("Note (optional)")
        if st.form_submit_button("Save"):
            amount_paise = round(amount * 100)
            if amount_paise <= 0:
                st.error("Enter an amount above zero.")
            else:
                db.add_transaction(goal_id, amount_paise, date.today().isoformat(), note)
                st.success("Savings added!")

st.header("Your garden")
goals = db.get_goals()

if not goals:
    st.info("Your garden is empty. Add a goal to plant a seed.")

columns = st.columns(3)
for index, goal in enumerate(goals):
    percent = rules.progress_percent(goal["saved_paise"], goal["target_paise"])
    emoji, stage = rules.plant_stage(percent)
    with columns[index % 3].container(border=True):
        st.markdown(
            f"<div style='font-size:64px; text-align:center'>{emoji}</div>",
            unsafe_allow_html=True,
        )
        st.subheader(goal["name"])
        st.progress(percent)
        st.write(f"{stage} · {percent}% · {rules.points(percent)} points")
        st.caption(
            f"₹{goal['saved_paise'] / 100:,.2f} of ₹{goal['target_paise'] / 100:,.2f}"
        )
        if percent >= 100:
            st.success("🏅 Goal reached!")