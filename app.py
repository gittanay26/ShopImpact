import streamlit as st
import pandas as pd
from datetime import date
import random
import html

st.set_page_config(page_title="ShopImpact | Shop Smarter, Live Greener", page_icon="🌱", layout="wide")

# Illustrative educational factors in kg CO2e per INR; replace with sourced data.
PRODUCT_FACTORS = {
    "Clothing": 0.00035, "Footwear": 0.00042, "Electronics": 0.00055,
    "Home & Furniture": 0.00030, "Personal Care": 0.00018,
    "Books & Stationery": 0.00012, "Food & Groceries": 0.00022,
    "Second-hand item": 0.00006, "Other": 0.00025,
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
    st.session_state.dark = False

bg, panel, fg, muted = ("#14251D", "#20372B", "#F2F7F1", "#B9C9BD") if st.session_state.dark else ("#F4F7EF", "#FFFFFF", "#20372B", "#647568")
st.markdown(f"""
<style>
.stApp{{background:{bg};color:{fg}}}
.block-container{{max-width:1440px;padding-top:1.5rem}}
h1,h2,h3,p,label{{color:{fg}}}
.hero{{background:linear-gradient(115deg,#173D2A,#347A4B 60%,#8AAE72);padding:28px 32px;border-radius:24px;color:white;margin-bottom:18px}}
.hero h1{{color:white;font-size:2.4rem;margin:0}} .hero p{{color:#E5F2E5;margin:8px 0 0}}
.metric{{background:{panel};border:1px solid #DCE7D8;border-radius:18px;padding:17px;min-height:100px}}
.metric small{{color:{muted}}}.metric strong{{display:block;font-size:1.8rem;color:{fg};margin-top:5px}}
.card{{background:{panel};border:1px solid #DCE7D8;border-radius:18px;padding:17px;margin-bottom:12px}}
.badge{{display:inline-block;background:#E4F2DF;color:#245A37;padding:7px 12px;border-radius:30px;margin:4px;font-weight:700}}
div.stButton>button[kind="primary"]{{background:#347A4B;color:white;border:0;border-radius:12px;font-weight:700}}
[data-testid="stSidebar"]{{background:{panel}}}
</style>
""", unsafe_allow_html=True)

def impact(price, category):
    return float(price) * PRODUCT_FACTORS[category]

def current_month_rows():
    key = date.today().strftime("%Y-%m")
    return [p for p in st.session_state.purchases if p["date"].strftime("%Y-%m") == key]

def badges(rows):
    result = []
    total = sum(p["co2_kg"] for p in rows)
    if rows and total <= 5: result.append("🌿 Low Impact Shopper")
    if sum(p["ethical"] for p in rows) >= 2: result.append("🏅 Ethical Choice Champion")
    if len(rows) >= 5: result.append("🛍️ Mindful Planner")
    if any(p["category"] == "Second-hand item" for p in rows): result.append("♻️ Reuse Champion")
    return result or ["🌱 Your first green step"]

st.sidebar.markdown("## 🌱 ShopImpact")
st.sidebar.caption("Conscious shopping companion")
st.sidebar.toggle("Dark / high-contrast mode", key="dark")
st.sidebar.markdown("---")
st.sidebar.write("Buy thoughtfully • Repair • Reuse • Recycle")
st.sidebar.caption("CO₂ figures are educational estimates, not verified product assessments.")

st.markdown('<div class="hero"><h1>🌱 ShopImpact</h1><p>Shop smarter. Live greener. Make every purchase more mindful.</p></div>', unsafe_allow_html=True)
rows = current_month_rows()
spend = sum(p["price"] for p in rows)
co2 = sum(p["co2_kg"] for p in rows)
ethical = sum(p["ethical"] for p in rows)
cols = st.columns(4)
for c, label, value in zip(cols, ["Monthly spending", "Estimated CO₂ impact", "Purchases logged", "Ethical choices"],
                           [f"₹{spend:,.0f}", f"{co2:.2f} kg", str(len(rows)), str(ethical)]):
    c.markdown(f'<div class="metric"><small>{label}</small><strong>{value}</strong></div>', unsafe_allow_html=True)

left, right = st.columns([1.2, .8], gap="large")
with left:
    st.markdown("## 🛒 Log a planned purchase")
    with st.form("purchase", clear_on_submit=True):
        a,b = st.columns(2)
        with a:
            category = st.selectbox("Product type", list(PRODUCT_FACTORS))
            brand = st.text_input("Brand / seller", placeholder="e.g. local shop")
        with b:
            price = st.number_input("Price (INR)", min_value=1.0, value=1000.0, step=100.0)
            purchase_date = st.date_input("Purchase date", value=date.today())
        ethical_choice = st.checkbox("I checked this is an ethical / lower-impact choice")
        add = st.form_submit_button("Calculate & add purchase", type="primary", use_container_width=True)
    if add:
        value = impact(price, category)
        st.session_state.purchases.append({"date":purchase_date,"category":category,"brand":brand.strip() or "Not specified",
                                           "price":float(price),"co2_kg":value,"ethical":ethical_choice})
        st.success(f"Purchase added. Estimated impact: {value:.3f} kg CO₂e.")
        st.info("A greener next step: " + random.choice(ALTERNATIVES[category]))
        st.rerun()

    st.markdown("## 📊 Monthly impact dashboard")
    if rows:
        df = pd.DataFrame(rows)
        st.markdown("**Spending by product type**")
        st.bar_chart(df.groupby("category")["price"].sum())
        st.markdown("**Estimated CO₂ impact by product type**")
        st.bar_chart(df.groupby("category")["co2_kg"].sum())
    else:
        st.info("Your monthly dashboard will appear after your first purchase.")

with right:
    st.markdown("## 🌿 Your eco progress")
    st.markdown("""<div class="card"><svg viewBox="0 0 300 180" width="100%">
    <path d="M150 145 C145 105 145 65 153 28" stroke="#347A4B" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M151 92 C95 92 70 60 78 35 C117 31 145 54 151 92Z" fill="#8DBB75" stroke="#347A4B" stroke-width="3"/>
    <path d="M153 69 C167 27 211 15 238 33 C231 72 195 91 153 69Z" fill="#B5D99A" stroke="#347A4B" stroke-width="3"/>
    <path d="M151 92 L91 43 M153 69 L221 37" stroke="#347A4B" stroke-width="2"/>
    </svg><div style="text-align:center;font-weight:700">Small choices can grow into meaningful habits.</div></div>""", unsafe_allow_html=True)
    st.markdown("### 🏅 Your badges")
    st.markdown('<div class="card">' + "".join(f'<span class="badge">{html.escape(x)}</span>' for x in badges(rows)) + '</div>', unsafe_allow_html=True)
    st.markdown("### 🌍 Greener alternatives")
    choice = st.selectbox("Choose a category", list(ALTERNATIVES), key="alt")
    for tip in ALTERNATIVES[choice]: st.write("• " + tip)
    st.markdown("### 💡 Eco tip")
    if st.button("Show another eco tip"): st.session_state.eco_tip = random.choice(TIPS)
    st.markdown(f'<div class="card">{html.escape(st.session_state.eco_tip)}</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("## 🧾 Purchase history")
if st.session_state.purchases:
    hist = pd.DataFrame(st.session_state.purchases)
    view = hist.copy()
    view["date"] = view["date"].astype(str)
    view["price"] = view["price"].map(lambda x:f"₹{x:,.0f}")
    view["co2_kg"] = view["co2_kg"].map(lambda x:f"{x:.3f} kg")
    view["ethical"] = view["ethical"].map(lambda x:"Yes" if x else "Not marked")
    st.dataframe(view.rename(columns={"date":"Date","category":"Product type","brand":"Brand","price":"Price","co2_kg":"Estimated CO₂e","ethical":"Ethical choice"}),
                 use_container_width=True, hide_index=True)
    csv = hist.copy()
    csv["date"] = csv["date"].astype(str)
    st.download_button("⬇️ Download purchase history (CSV)", csv.to_csv(index=False).encode("utf-8"),
                       "shopimpact_purchase_history.csv", "text/csv")
    if st.button("Clear all purchase history"):
        st.session_state.purchases = []
        st.rerun()
else:
    st.caption("No purchases yet. Add one above to start your record.")

with st.expander("How is the CO₂ estimate calculated?"):
    st.write("The assignment specifies price × multiplier. This prototype uses illustrative category multipliers in kg CO₂e per INR. They are placeholders for demonstration, not verified product lifecycle data.")
    st.dataframe(pd.DataFrame([{"Product type":k,"Illustrative factor (kg CO₂e / INR)":v} for k,v in PRODUCT_FACTORS.items()]),
                 use_container_width=True, hide_index=True)
    st.caption("Before final submission, research reliable factors, cite sources and update PRODUCT_FACTORS.")
st.markdown('<div style="text-align:center;padding:24px;color:#718174"><b>ShopImpact</b> · Mindful choices, one purchase at a time.</div>', unsafe_allow_html=True)
