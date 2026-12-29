from datetime import date

import streamlit as st
import csv_loader
import categorizer
import db
import rules
db.create_tables()
db.load_demo_data(date.today())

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

st.header("Add or withdraw savings")
goals_by_id = {goal["id"]: goal for goal in db.get_goals()}

if not goals_by_id:
    st.info("Add a goal first.")
else:
    with st.form("savings_form", clear_on_submit=True):
        goal_id = st.selectbox(
            "Goal", list(goals_by_id), format_func=lambda i: goals_by_id[i]["name"]
        )
        action = st.radio("Action", ["Save", "Withdraw"], horizontal=True)
        amount = st.number_input("Amount (₹)", min_value=0.0, step=100.0)
        note = st.text_input("Note (optional)")
        if st.form_submit_button("Confirm"):
            goal = goals_by_id[goal_id]
            amount_paise = round(amount * 100)
            if amount_paise <= 0:
                st.error("Enter an amount above zero.")
            elif action == "Withdraw" and amount_paise > goal["saved_paise"]:
                st.error("You can't withdraw more than you've saved.")
            else:
                if action == "Withdraw":
                    amount_paise = -amount_paise
                db.add_transaction(goal_id, amount_paise, date.today().isoformat(), note)
                st.success(f"{action}: ₹{amount:,.2f} for {goal['name']}")
def save_split(split):
    for goal_id, paise in split.items():
        if paise > 0:
            db.add_transaction(goal_id, paise, date.today().isoformat(), "Payday")
    del st.session_state["split"]


st.header("Payday")
income = st.number_input("Paycheck (₹)", min_value=0.0, step=1000.0)
share = st.slider("Percent to save", 0, 100, 20)

if st.button("💰 Payday"):
    # rupees × percent gives paise
    st.session_state["split"] = rules.suggest_split(
        round(income * share), db.get_goals(), date.today()
    )

if "split" in st.session_state:
    split = st.session_state["split"]
    names = {goal["id"]: goal["name"] for goal in db.get_goals()}
    if not any(split.values()):
        st.info("Nothing to split. Check the amount, or add an unfinished goal.")
    else:
        for goal_id, paise in split.items():
            st.write(f"{names[goal_id]}: ₹{paise / 100:,.2f}")
        st.caption("This is simple arithmetic, not financial advice.")
        st.button("Save this split", on_click=save_split, args=(split,))

st.header("Upload a statement")
file = st.file_uploader("CSV file", type="csv")

if file:
    try:
        good, bad = csv_loader.load_statement(file)
    except ValueError as error:
        st.error(f"Couldn't read this file. {error}")
    else:
        st.success(f"Loaded {len(good)} rows.")
        if bad:
            st.warning(f"Rejected data rows: {', '.join(map(str, bad))}")
        totals = {}
        for r in good:
            category = categorizer.categorize(r["description"], r["amount_paise"])
            if r["amount_paise"] < 0:
                totals[category] = totals.get(category, 0) + (-r["amount_paise"]) / 100
            st.text(
                f"{r['date']} | {r['description']} | {category} | "
                f"₹{r['amount_paise'] / 100:,.2f}"
            )

        if totals:
            st.subheader("Spending by category")
            biggest = max(totals.values())
            for category, amount in sorted(
                totals.items(), key=lambda item: item[1], reverse=True
            ):
                st.write(f"{category}: ₹{amount:,.2f}")
                st.progress(amount / biggest)

st.header("Your garden")
goals = db.get_goals()

if not goals:
    st.info("Your garden is empty. Add a goal to plant a seed.")

columns = st.columns(3)
for index, goal in enumerate(goals):
    percent = rules.progress_percent(goal["saved_paise"], goal["target_paise"])
    emoji, stage = rules.plant_stage(percent)
    dates = db.get_deposit_dates(goal["id"])
    wilted = rules.is_wilted(dates, date.today()) and percent < 100
    if wilted:
        emoji = "🥀"
    with columns[index % 3].container(border=True):
        st.markdown(
            f"<div style='font-size:64px; text-align:center'>{emoji}</div>",
            unsafe_allow_html=True,
        )
        st.subheader(goal["name"])
        st.progress(percent)
        st.write(f"{stage} · {percent}% · {rules.points(percent)} points")
        st.write(f"🔥 Streak: {rules.streak(dates, date.today())} month(s)")
        if percent < 100:
            need = rules.monthly_needed(goal, date.today())
            st.write(f"📅 Save ₹{need / 100:,.2f} a month to finish by {goal['deadline']}")
            finish = rules.expected_finish(goal, dates, date.today())
            if finish:
                st.write(f"⏳ At your pace: {finish:%b %Y}")
            else:
                st.write("⏳ Save something to see a finish date")
            st.caption("Simple arithmetic, not financial advice.")
        for badge in rules.badges(percent, rules.streak(dates, date.today()), bool(dates)):
            st.write(badge)
        if wilted:
            st.warning("Wilted. Any deposit brings it back.")
        st.caption(
            f"₹{goal['saved_paise'] / 100:,.2f} of ₹{goal['target_paise'] / 100:,.2f}"
        )
        if percent >= 100:
            st.success("🏅 Goal reached!")