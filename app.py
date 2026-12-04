import streamlit as st
import pandas as pd
from datetime import date
import random
import html

st.set_page_config(
    page_title="ShopImpact | Conscious Shopping",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Educational demonstration factors only; replace with researched, cited data.
PRODUCT_FACTORS = {
    "Clothing": 0.00035,
    "Footwear": 0.00042,
    "Electronics": 0.00055,
    "Home & Furniture": 0.00030,
    "Personal Care": 0.00018,
    "Books & Stationery": 0.00012,
    "Food & Groceries": 0.00022,
    "Second-hand item": 0.00006,
    "Other": 0.00025,
}

ALTERNATIVES = {
    "Clothing": ["Choose durable basics", "Look for recycled or responsibly sourced fibres", "Try repair, swapping or second-hand options"],
    "Footwear": ["Choose repairable footwear", "Look for recycled materials", "Replace only when needed"],
    "Electronics": ["Repair or upgrade your current device", "Consider refurbished electronics", "Compare energy efficiency and product lifespan"],
    "Home & Furniture": ["Choose durable, repairable furniture", "Consider reclaimed materials", "Explore second-hand furniture"],
    "Personal Care": ["Choose refill packs", "Look for minimal packaging", "Prefer concentrated products where suitable"],
    "Books & Stationery": ["Borrow or buy second-hand books", "Choose recycled paper", "Use refillable stationery"],
    "Food & Groceries": ["Plan meals to reduce food waste", "Choose seasonal local produce where practical", "Prefer less packaging"],
    "Second-hand item": ["Maintain the item for as long as possible", "Repair rather than replace", "Pass it on when no longer needed"],
    "Other": ["Choose durable products", "Compare packaging and repair options", "Consider borrowing or buying second-hand"],
}

TIPS = [
    "A product you already own is often the lowest-impact option.",
    "Repairing and reusing can reduce the need for a new purchase.",
    "Buying fewer, longer-lasting items can be a practical habit.",
    "Second-hand shopping can extend a product's useful life.",
    "A thoughtful purchase is better than a rushed purchase.",
]

if "purchases" not in st.session_state:
    st.session_state.purchases = []
if "eco_tip" not in st.session_state:
    st.session_state.eco_tip = TIPS[0]
if "dark" not in st.session_state:
    st.session_state.dark = True

# Palette: deep navy + teal + mint. Dark mode uses the same accent colours.
if st.session_state.dark:
    # High-contrast dark palette: near-black navy surfaces, bright text, vivid teal accents.
    BG, SURFACE, TEXT, MUTED, BORDER = "#070D18", "#111D2E", "#FFFFFF", "#D0DCE8", "#40536B"
    INPUT_BG, ACCENT, ACCENT_HOVER = "#0A1423", "#00C9B7", "#00A99A"
else:
    BG, SURFACE, TEXT, MUTED, BORDER = "#F3F7F8", "#FFFFFF", "#183447", "#526A79", "#C9D9DF"
    INPUT_BG, ACCENT, ACCENT_HOVER = "#FFFFFF", "#087F78", "#06645F"

st.markdown(f"""
<style>
:root {{ --teal:{ACCENT}; --teal2:#20A69A; --mint:#DDF3ED; --navy:#16364A; }}
.stApp, [data-testid="stAppViewContainer"] {{ background:{BG}; color:{TEXT}; }}
[data-testid="stHeader"] {{ background:{BG}; }}
[data-testid="stToolbar"] {{ right:1rem; }}
.block-container {{ max-width:1420px; padding-top:1.6rem; padding-bottom:3rem; }}
h1,h2,h3,h4,p,label,span,li {{ color:{TEXT}; }}
[data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li {{ color:{TEXT}; }}
.stCaption, [data-testid="stCaptionContainer"] {{ color:{MUTED}!important; }}
[data-testid="stSidebar"] {{ background:{SURFACE}; border-right:1px solid {BORDER}; }}
[data-testid="stSidebar"] .block-container {{ padding-top:1.5rem; }}
.hero {{ background:linear-gradient(115deg,#102F43 0%,#126D70 58%,#39A99A 100%); padding:30px 34px; border-radius:24px; color:#fff; margin-bottom:22px; box-shadow:0 12px 30px rgba(16,65,75,.14); }}
.hero h1 {{ color:#fff!important; font-size:2.35rem; letter-spacing:-.7px; margin:0; }}
.hero p {{ color:#DDF7F0!important; margin:8px 0 0; font-size:1.02rem; }}
.eyebrow {{ color:#79D7C6!important; font-size:.76rem; font-weight:800; letter-spacing:1.6px; text-transform:uppercase; margin-bottom:7px; }}
.metric {{ background:{SURFACE}; border:1px solid {BORDER}; border-radius:18px; padding:18px 19px; min-height:116px; box-shadow:0 5px 16px rgba(25,60,75,.045); }}
.metric small {{ color:{MUTED}; font-size:.82rem; }}
.metric strong {{ display:block; font-size:1.75rem; color:{TEXT}; margin-top:7px; letter-spacing:-.5px; }}
.metric .symbol {{ float:right; font-size:1.25rem; }}
.panel {{ background:{SURFACE}; border:1px solid {BORDER}; border-radius:20px; padding:20px; margin-bottom:16px; box-shadow:0 5px 16px rgba(25,60,75,.04); }}
.panel-title {{ font-size:1.06rem; font-weight:750; margin-bottom:5px; }}
.panel-sub {{ color:{MUTED}; font-size:.88rem; margin-bottom:14px; }}
.badge {{ display:inline-block; background:#DDF3ED; color:#12645F!important; padding:8px 12px; border-radius:30px; margin:4px 5px 4px 0; font-size:.82rem; font-weight:750; }}
div.stButton>button,div.stFormSubmitButton>button {{ border-radius:12px; font-weight:700; border:1px solid {BORDER}; min-height:2.7rem; }}
div.stButton>button[kind="primary"],div.stFormSubmitButton>button[kind="primary"] {{ background:{ACCENT}; color:#041018; border:0; }}
div.stButton>button[kind="primary"]:hover,div.stFormSubmitButton>button[kind="primary"]:hover {{ background:{ACCENT_HOVER}; color:white; }}
div.stButton>button, div.stFormSubmitButton>button {{ background:{SURFACE}; color:{TEXT}; }}
[data-baseweb="input"] input, [data-baseweb="textarea"] textarea, [data-baseweb="select"] > div, [data-testid="stDateInput"] input, [data-testid="stNumberInput"] input {{ background:{INPUT_BG}!important; color:{TEXT}!important; border-color:{BORDER}!important; }}
[data-baseweb="select"] *, [data-testid="stSelectbox"] *, [data-testid="stMultiSelect"] * {{ color:{TEXT}; }}
[data-testid="stWidgetLabel"] p {{ color:{TEXT}!important; }}
[data-testid="stAlert"] {{ border:1px solid {BORDER}; }}
[data-testid="stExpander"] {{ background:{SURFACE}; border:1px solid {BORDER}; border-radius:14px; }}
[data-testid="stRadio"] label, [data-testid="stCheckbox"] label, [data-testid="stToggle"] label {{ color:{TEXT}!important; }}
.stProgress > div > div {{ background:{ACCENT}; }}
[data-testid="stDataFrame"] {{ border:1px solid {BORDER}; border-radius:14px; overflow:hidden; }}
[data-testid="stMetric"] {{ background:{SURFACE}; border:1px solid {BORDER}; border-radius:16px; padding:14px; }}
hr {{ border-color:{BORDER}; }}
small, .stCaption {{ color:{MUTED}; }}
</style>
""", unsafe_allow_html=True)


def impact(price, category):
    return float(price) * PRODUCT_FACTORS[category]


def current_month_rows():
    month_key = date.today().strftime("%Y-%m")
    return [p for p in st.session_state.purchases if p["date"].strftime("%Y-%m") == month_key]


def get_badges(rows):
    earned = []
    total_co2 = sum(p["co2_kg"] for p in rows)
    if rows and total_co2 <= 5:
        earned.append("🌿 Low Impact Shopper")
    if sum(bool(p["ethical"]) for p in rows) >= 2:
        earned.append("🏅 Ethical Choice Champion")
    if len(rows) >= 5:
        earned.append("🛍️ Mindful Planner")
    if any(p["category"] == "Second-hand item" for p in rows):
        earned.append("♻️ Reuse Champion")
    return earned or ["🌱 Your first green step"]


def show_hero(kicker, title, subtitle):
    st.markdown(
        f'<div class="hero"><div class="eyebrow">{html.escape(kicker)}</div>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p></div>',
        unsafe_allow_html=True,
    )


def show_metrics(rows):
    spending = sum(p["price"] for p in rows)
    co2_total = sum(p["co2_kg"] for p in rows)
    ethical_count = sum(bool(p["ethical"]) for p in rows)
    metrics = [
        ("Monthly spending", f"₹{spending:,.0f}", "₹"),
        ("Estimated CO₂e", f"{co2_total:.3f} kg", "♧"),
        ("Purchases logged", str(len(rows)), "▤"),
        ("Ethical choices", str(ethical_count), "✳"),
    ]
    cols = st.columns(4)
    for col, (label, value, symbol) in zip(cols, metrics):
        col.markdown(
            f'<div class="metric"><span class="symbol">{symbol}</span>'
            f'<small>{label}</small><strong>{value}</strong></div>',
            unsafe_allow_html=True,
        )


def purchase_form():
    st.markdown("### Add a purchase")
    st.caption("Record a planned or completed purchase to estimate its educational impact.")
    with st.form("purchase_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            category = st.selectbox("Product category", list(PRODUCT_FACTORS), key="purchase_category")
            brand = st.text_input("Brand / seller", placeholder="e.g. local shop")
        with c2:
            price = st.number_input("Price (INR)", min_value=1.0, value=1000.0, step=100.0)
            purchase_date = st.date_input("Purchase date", value=date.today())
        ethical = st.checkbox("I checked whether this is an ethical / lower-impact choice")
        submitted = st.form_submit_button("＋  Calculate & add purchase", type="primary", use_container_width=True)
    if submitted:
        estimate = impact(price, category)
        st.session_state.purchases.append({
            "date": purchase_date,
            "category": category,
            "brand": brand.strip() or "Not specified",
            "price": float(price),
            "co2_kg": estimate,
            "ethical": ethical,
        })
        st.success(f"Purchase saved. Illustrative estimate: {estimate:.4f} kg CO₂e.")
        st.info("A greener next step: " + random.choice(ALTERNATIVES[category]))
        st.rerun()


def purchase_history():
    st.markdown("### Purchase records")
    if not st.session_state.purchases:
        st.info("No purchases recorded yet. Add your first purchase from Purchase Studio.")
        return
    history = pd.DataFrame(st.session_state.purchases)
    filter_options = ["All categories"] + list(PRODUCT_FACTORS)
    selected = st.selectbox("Filter by category", filter_options, key="history_filter")
    filtered = history if selected == "All categories" else history[history["category"] == selected]
    display = filtered.copy()
    display["date"] = display["date"].astype(str)
    display["price"] = display["price"].map(lambda x: f"₹{x:,.0f}")
    display["co2_kg"] = display["co2_kg"].map(lambda x: f"{x:.4f} kg")
    display["ethical"] = display["ethical"].map(lambda x: "Yes" if x else "Not marked")
    display = display.rename(columns={
        "date": "Date", "category": "Category", "brand": "Brand / seller",
        "price": "Price", "co2_kg": "Estimated CO₂e", "ethical": "Ethical choice",
    })
    st.dataframe(display, use_container_width=True, hide_index=True)
    csv = filtered.copy()
    csv["date"] = csv["date"].astype(str)
    st.download_button(
        "↓  Download CSV", csv.to_csv(index=False).encode("utf-8"),
        "shopimpact_purchase_history.csv", "text/csv",
    )
    confirm = st.checkbox("I understand this will clear the purchase records in this current session.", key="confirm_clear")
    if st.button("Clear purchase history", disabled=not confirm):
        st.session_state.purchases = []
        st.session_state.confirm_clear = False
        st.rerun()


# First-time welcome and optional guided tour. Choosing "No" continues straight to the app.
if "welcome_choice" not in st.session_state:
    st.session_state.welcome_choice = None
if "tour_step" not in st.session_state:
    st.session_state.tour_step = 0
if "tour_finished" not in st.session_state:
    st.session_state.tour_finished = False

TOUR_STEPS = [
    ("🏠 Overview", "Your home screen. It gives you a quick monthly snapshot: total spending, estimated CO₂e, number of purchases and ethical choices. You can also see a monthly chart, a daily eco tip and a shortcut to add a purchase."),
    ("🛒 Purchase Studio", "Use this section whenever you want to record a planned or completed purchase. Select the product category, enter the brand or seller, price and date, then mark the ethical-choice checkbox only if you have checked the choice yourself. ShopImpact calculates an educational CO₂e estimate and suggests greener alternatives."),
    ("📊 Impact Analytics", "Explore your current-month data through charts. Compare spending and estimated CO₂e across product categories. Charts appear after you have added purchases for the current month."),
    ("🏅 Eco Achievements", "See the badges earned from your current-month records. You can also browse practical alternatives by product category and refresh the eco tip. Badges are simple motivational milestones, not official certifications."),
    ("📜 Purchase History", "Review the purchases recorded during this session. Filter the list by category and download a CSV file for a spreadsheet. You can clear the records after confirming. Note: this prototype keeps data in the current session, so it may reset when the session or server restarts."),
    ("ℹ️ Understanding the CO₂e estimate", "The estimate is calculated using purchase price × an illustrative category multiplier. It is for demonstrating the programming concept only; it is not a verified product carbon footprint or lifecycle assessment. The ethical-choice checkbox is your own declaration, not an independent brand verification."),
]

if st.session_state.welcome_choice is None and not st.session_state.tour_finished:
    show_hero("WELCOME TO SHOPIMPACT", "Your conscious shopping companion.", "A quick optional introduction before you explore the dashboard.")
    st.markdown("### Are you a new user?")
    st.write("Would you like a guided explanation of every feature? You can skip it and use the normal app immediately.")
    yes_col, no_col = st.columns(2)
    with yes_col:
        if st.button("Yes — show me around", type="primary", use_container_width=True):
            st.session_state.welcome_choice = "yes"
            st.rerun()
    with no_col:
        if st.button("No — open the app", use_container_width=True):
            st.session_state.welcome_choice = "no"
            st.rerun()
    st.stop()

if st.session_state.welcome_choice == "yes" and not st.session_state.tour_finished:
    step_index = st.session_state.tour_step
    tour_title, tour_description = TOUR_STEPS[step_index]
    show_hero("OPTIONAL GUIDED TOUR", "Get to know ShopImpact.", "We will explain each section one by one. You can skip the tour at any time.")
    st.progress((step_index + 1) / len(TOUR_STEPS), text=f"Feature {step_index + 1} of {len(TOUR_STEPS)}")
    st.markdown(f'<div class="panel"><div class="eyebrow">FEATURE {step_index + 1}</div><div class="panel-title" style="font-size:1.5rem">{html.escape(tour_title)}</div><p>{html.escape(tour_description)}</p></div>', unsafe_allow_html=True)
    back_col, next_col, skip_col = st.columns([1, 1, 1])
    with back_col:
        if st.button("← Back", disabled=step_index == 0, use_container_width=True):
            st.session_state.tour_step -= 1
            st.rerun()
    with next_col:
        button_label = "Finish tour ✓" if step_index == len(TOUR_STEPS) - 1 else "Next →"
        if st.button(button_label, type="primary", use_container_width=True):
            if step_index == len(TOUR_STEPS) - 1:
                st.session_state.tour_finished = True
                st.session_state.welcome_choice = "no"
            else:
                st.session_state.tour_step += 1
            st.rerun()
    with skip_col:
        if st.button("Skip tour", use_container_width=True):
            st.session_state.tour_finished = True
            st.session_state.welcome_choice = "no"
            st.rerun()
    st.stop()

# Sidebar navigation
with st.sidebar:
    st.markdown("# 🌱 ShopImpact")
    st.caption("CONSCIOUS SHOPPING COMPANION")
    st.toggle("Dark / high-contrast mode", key="dark")
    st.markdown("---")
    pages = ["Overview", "Purchase Studio", "Impact Analytics", "Eco Achievements", "Purchase History"]
    requested_page = st.session_state.pop("nav_request", "Overview")
    page = st.radio(
        "WORKSPACE",
        pages,
        index=pages.index(requested_page) if requested_page in pages else 0,
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown("**Small choices. Better habits.**")
    st.caption("Use the navigation above to move between app sections.")
    st.caption("CO₂ figures are educational estimates, not verified product assessments.")

rows = current_month_rows()
all_rows = st.session_state.purchases

if page == "Overview":
    show_hero("YOUR CONSCIOUS SHOPPING SPACE", "Shop smarter. Live greener.", "A clearer view of your purchases, spending and estimated environmental impact.")
    show_metrics(rows)
    with st.expander("How to use ShopImpact — what is where?"):
        st.markdown("""
        **1. Overview** — Your home screen. See this month's spending, estimated CO₂e, number of purchases and ethical choices.

        **2. Purchase Studio** — Add a planned or completed purchase. Choose its category, enter seller and price, select the date, and optionally mark that you checked its ethical/lower-impact credentials. The app calculates an educational estimate and suggests alternatives.

        **3. Impact Analytics** — Compare spending and estimated CO₂e across product categories for the current month.

        **4. Eco Achievements** — View badges earned from the records in this month's log and browse practical greener alternatives and tips.

        **5. Purchase History** — Filter saved records by category and download them as a CSV spreadsheet. You can clear the current session's records here.

        **Important:** This prototype stores records in the current Streamlit session. They may reset when the session/server restarts. CO₂e values use illustrative category multipliers, not verified product-level measurements.
        """)
    st.write("")
    left, right = st.columns([1.25, .75], gap="large")
    with left:
        st.markdown('<div class="panel"><div class="panel-title">Your monthly snapshot</div><div class="panel-sub">A quick look at this month\'s shopping activity.</div>', unsafe_allow_html=True)
        if rows:
            summary = pd.DataFrame(rows).groupby("category")["price"].sum().sort_values(ascending=False)
            st.bar_chart(summary, color="#20A69A")
        else:
            st.info("Your chart will appear after you add your first purchase.")
        st.markdown('</div>', unsafe_allow_html=True)
        if st.button("＋  Log a purchase", type="primary", use_container_width=True):
            st.session_state["nav_request"] = "Purchase Studio"
            st.rerun()
    with right:
        st.markdown('<div class="panel"><div class="panel-title">🌿 Your eco progress</div><div class="panel-sub">Every mindful decision is a step forward.</div><div style="font-size:5rem;text-align:center">🌱</div><div style="text-align:center;font-weight:700">Small choices can grow into meaningful habits.</div></div>', unsafe_allow_html=True)
        st.markdown('<div class="panel"><div class="panel-title">💡 Thought for today</div>', unsafe_allow_html=True)
        st.write(st.session_state.eco_tip)
        if st.button("Show another tip", use_container_width=True):
            st.session_state.eco_tip = random.choice(TIPS)
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Purchase Studio":
    show_hero("PURCHASE WORKSPACE", "Make every purchase count.", "This is where you enter purchase details and receive an estimated impact plus practical alternatives.")
    a, b = st.columns([1.2, .8], gap="large")
    with a:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        purchase_form()
        st.markdown('</div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="panel"><div class="panel-title">🌿 Consider before you buy</div><div class="panel-sub">A quick mindful-purchase checklist.</div></div>', unsafe_allow_html=True)
        for item in ["Do I really need this item?", "Can I repair or reuse something I own?", "Is a durable or second-hand option available?", "Can I reduce unnecessary packaging?"]:
            st.markdown(f"- {item}")
        st.markdown('<div class="panel"><div class="panel-title">Suggested alternative</div>', unsafe_allow_html=True)
        chosen = st.selectbox("Explore a category", list(ALTERNATIVES), key="studio_alternative")
        for suggestion in ALTERNATIVES[chosen]:
            st.write("• " + suggestion)
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Impact Analytics":
    show_hero("DATA & INSIGHTS", "Understand your impact.", "This section compares current-month spending and illustrative CO₂e estimates by product category.")
    show_metrics(rows)
    if rows:
        data = pd.DataFrame(rows)
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.markdown('<div class="panel"><div class="panel-title">Spending by category</div>', unsafe_allow_html=True)
            st.bar_chart(data.groupby("category")["price"].sum(), color="#2785A5")
            st.markdown('</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="panel"><div class="panel-title">Estimated CO₂e by category</div>', unsafe_allow_html=True)
            st.bar_chart(data.groupby("category")["co2_kg"].sum(), color="#20A69A")
            st.markdown('</div>', unsafe_allow_html=True)
        st.caption("These estimates use illustrative category multipliers. They are not verified product lifecycle assessments.")
    else:
        st.info("No purchases logged this month yet. Add a purchase to unlock your analytics.")

elif page == "Eco Achievements":
    show_hero("MILESTONES & MOTIVATION", "Your greener habits.", "This section explains your badges and gives ideas for lower-impact shopping choices.")
    badges = get_badges(rows)
    st.markdown('<div class="panel"><div class="panel-title">Your badges</div><div class="panel-sub">Based on purchases recorded this month.</div>' + "".join(f'<span class="badge">{html.escape(b)}</span>' for b in badges) + '</div>', unsafe_allow_html=True)
    st.markdown("### Greener alternatives")
    category = st.selectbox("Choose a product category", list(ALTERNATIVES), key="achievement_category")
    for suggestion in ALTERNATIVES[category]:
        st.markdown(f"- {suggestion}")
    st.markdown("### Eco tips")
    st.write(st.session_state.eco_tip)
    if st.button("Refresh eco tip"):
        st.session_state.eco_tip = random.choice(TIPS)
        st.rerun()

elif page == "Purchase History":
    show_hero("YOUR RECORDS", "Purchase history.", "This section stores the purchases logged in the current session. Filter them or export a CSV copy.")
    purchase_history()

with st.expander("How is the CO₂e estimate calculated?"):
    st.write("The assignment model is price × multiplier. This prototype uses illustrative category multipliers in kg CO₂e per INR. They are placeholders for demonstration, not verified product lifecycle data.")
    st.dataframe(
        pd.DataFrame([{"Product category": k, "Illustrative factor (kg CO₂e / INR)": v} for k, v in PRODUCT_FACTORS.items()]),
        use_container_width=True,
        hide_index=True,
    )
    st.caption("Before final submission, research reliable factors, cite sources and update PRODUCT_FACTORS.")

st.markdown("<div style='text-align:center;padding:28px 8px 8px;color:#78909C'> <b>ShopImpact</b> · Mindful choices, one purchase at a time.</div>", unsafe_allow_html=True)

