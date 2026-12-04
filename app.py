import streamlit as st
import pandas as pd
from datetime import date, datetime
import html
import plotly.express as px

st.set_page_config(page_title="ShopImpact", page_icon="🌱", layout="wide", initial_sidebar_state="collapsed")

FACTORS = {"Clothing": .00035, "Footwear": .00042, "Electronics": .00055, "Home & Furniture": .00030, "Personal Care": .00018, "Books & Stationery": .00012, "Food & Groceries": .00022, "Second-hand": .00006, "Other": .00025}
IDEAS = {
"Clothing":["Choose durable items you will wear often.","Repair, swap or explore second-hand clothing.","Check fabric and care information."],
"Footwear":["Repair soles or stitching where practical.","Choose durable footwear for your regular use.","Consider pre-owned pairs in good condition."],
"Electronics":["Repair or upgrade before replacing.","Compare energy efficiency and expected lifespan.","Consider certified refurbished devices."],
"Home & Furniture":["Reuse, repair or upcycle existing furniture.","Look for durable and repairable designs.","Consider second-hand furniture."],
"Personal Care":["Choose refill packs where suitable.","Avoid buying products you already have.","Compare packaging and product size."],
"Books & Stationery":["Borrow or buy used books when possible.","Use refillable stationery.","Choose only the supplies you need."],
"Food & Groceries":["Plan meals to reduce food waste.","Choose seasonal produce when practical.","Store food properly and use leftovers."],
"Second-hand":["Check condition and repairability.","Prefer items you will use regularly.","Pass items on when you no longer need them."],
"Other":["Pause and check whether the item is needed.","Compare durability, repair and reuse options.","Look for less packaging where practical."]}
TIPS = ["Pause before checkout and ask whether you really need the item.","Repairing and reusing products can extend their useful life.","Compare durability and repair options, not just price.","Buying second-hand can keep useful products in circulation.","Planning purchases can help reduce spending and waste."]

if "purchases" not in st.session_state: st.session_state.purchases = []
if "page" not in st.session_state: st.session_state.page = "Overview"
if "budget" not in st.session_state: st.session_state.budget = 10000
if "tip" not in st.session_state: st.session_state.tip = 0

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@600;700;800&display=swap');
.stApp{background:radial-gradient(ellipse at 12% 0%,#17334b 0%,#091321 48%,#070d17 100%);color:#edf5ff;font-family:'DM Sans',sans-serif}
.block-container{max-width:1400px;padding-top:2rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Manrope',sans-serif;letter-spacing:-.03em;color:#f1f7ff}
p,label{color:#e5edf7}
.hero{background:linear-gradient(115deg,#12404a,#17364e 58%,#253b5b);border:1px solid #34576b;border-radius:28px;padding:28px 32px;margin:12px 0 22px;box-shadow:0 18px 45px #0003}
.kicker{color:#63e5d0;font-size:.76rem;font-weight:800;letter-spacing:.15em}
.hero h1{font-size:clamp(2rem,4vw,3rem);margin:.35rem 0}.hero p{color:#d0e3ef;margin:0}
div[data-testid="stMetric"]{background:linear-gradient(145deg,#172c44,#102137);border:1px solid #2b435d;border-radius:22px;padding:17px 19px;box-shadow:0 10px 28px #0002}
div[data-testid="stMetricLabel"] p{color:#a9bdd2!important}div[data-testid="stMetricValue"]{color:#f3f8ff!important}
div[data-testid="stForm"],div[data-testid="stExpander"]{background:#101f32;border:1px solid #2a405a;border-radius:22px!important;padding:18px}
.stTextInput input,.stNumberInput input,.stDateInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div{background:#0b1727!important;color:#f3f8ff!important;border:1px solid #344d68!important;border-radius:14px!important}
.stButton button,.stDownloadButton button,.stFormSubmitButton button{border-radius:16px!important;border:1px solid #36516d!important;background:#1a334d!important;color:#f4f8ff!important;padding:.65rem 1rem!important;transition:.18s}
.stButton button:hover,.stDownloadButton button:hover{border-color:#42dfc0!important;color:#42dfc0!important;transform:translateY(-1px)}
.stFormSubmitButton button{background:linear-gradient(100deg,#16a995,#42dfc0)!important;color:#061721!important;font-weight:800!important;border:0!important}
div[role="radiogroup"]{gap:.45rem}div[role="radiogroup"] label{background:#102138;border:1px solid #2b435d;border-radius:15px;padding:9px 13px}
div[role="radiogroup"] label:has(input:checked){background:#174c4c;border-color:#42dfc0}
.pill{display:inline-block;padding:6px 11px;border-radius:99px;background:#153d42;color:#72ead8;font-size:.76rem;font-weight:800}
.info-card{background:linear-gradient(145deg,#142940,#102036);border:1px solid #2a405a;border-radius:22px;padding:20px;margin:10px 0}
hr{border-color:#263b53!important}
</style>
""", unsafe_allow_html=True)

def get_df():
    return pd.DataFrame(st.session_state.purchases)

def co2(price, category):
    return float(price) * FACTORS[category]

def go(page):
    st.session_state.page = page
    st.rerun()

def intro(kicker, title, description):
    st.markdown(f'<div class="hero"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{description}</p></div>', unsafe_allow_html=True)

def contextual_guide(title, steps, button_help=None):
    """Inline, context-aware guide that explains the controls on the current screen."""
    with st.expander(f"ⓘ Guide: {title} — what to do here", expanded=False):
        for number, step in enumerate(steps, 1):
            st.markdown(f"**{number}.** {step}")
        if button_help:
            st.info(button_help)

def nav():
    pages = ["Overview", "Add purchase", "Analytics", "Eco guide", "Purchase history"]
    cols = st.columns(5)
    for col, label in zip(cols, pages):
        with col:
            active = st.session_state.page == label
            button_label = ("●  " if active else "") + label
            if st.button(button_label, key="nav_" + label, use_container_width=True, type="primary" if active else "secondary"):
                if st.session_state.page != label:
                    st.session_state.page = label
                    st.rerun()

def money(x):
    return f"₹{x:,.0f}"

head_a, head_b = st.columns([4, 1])
with head_a:
    st.markdown("## 🌱 ShopImpact")
    st.caption("CONSCIOUS SHOPPING COMPANION  ·  Make every purchase more mindful")
with head_b:
    with st.popover("ⓘ App guide", use_container_width=True):
        st.markdown("### How ShopImpact works")
        st.write("1. **Overview:** check your monthly spending, estimated footprint and budget.")
        st.write("2. **Add purchase:** enter an item and save it to your current session.")
        st.write("3. **Analytics:** explore category shares and monthly trends.")
        st.write("4. **Eco guide:** find practical alternatives and unlock badges.")
        st.write("5. **Purchase history:** search, remove and export your records.")
        st.caption("Tip: open the Guide panel inside each section for instructions specific to the controls on that screen.")
nav()
st.divider()

df = get_df()
page = st.session_state.page
today = date.today()

if page == "Overview":
    intro("YOUR SHOPPING, AT A GLANCE", "Shop smarter. Live greener.", "A clear home for your spending, estimated footprint and more mindful shopping habits.")
    if not df.empty:
        dates = pd.to_datetime(df["date"], errors="coerce")
        m = df[(dates.dt.month == today.month) & (dates.dt.year == today.year)]
    else: m = df
    spend = float(m["price"].sum()) if not m.empty else 0
    footprint = float(m["co2e"].sum()) if not m.empty else 0
    count = len(m)
    ethical = int(m["ethical"].sum()) if not m.empty else 0
    a,b,c,d = st.columns(4)
    a.metric("Monthly spending", money(spend))
    b.metric("Estimated CO₂e", f"{footprint:.2f} kg")
    c.metric("Purchases logged", count)
    d.metric("Ethical choices", ethical)
    st.caption("Monthly spending = sum of logged prices · CO₂e = educational estimate · Ethical choices = records you marked yourself.")
    contextual_guide("Overview", [
        "The four summary cards show this month's spending, estimated CO₂e, number of purchases and choices you marked as ethical.",
        "Set a monthly budget in the right-hand panel. The progress bar shows how much of that target has been used.",
        "The pie chart shows each category's share of spending; the line chart shows spending over the dates in the current month.",
        "Use Quick actions to jump directly to the purchase form, analytics or eco guide."
    ], "If a chart looks unusually large, check the prices in Purchase History. The app charts the values you entered.")
    left,right = st.columns([1.3,1])
    with left:
        st.subheader("Your monthly snapshot")
        if m.empty:
            st.info("Your dashboard is ready. Add your first purchase to see insights here.")
        else:
            category_spend = m.groupby("category", as_index=False)["price"].sum()
            fig_pie = px.pie(category_spend, names="category", values="price", hole=0.58,
                             title="Where your money goes", color_discrete_sequence=px.colors.sequential.Tealgrn)
            fig_pie.update_traces(textposition="inside", textinfo="percent+label",
                                  hovertemplate="<b>%{label}</b><br>Spend: ₹%{value:,.0f}<br>Share: %{percent}<extra></extra>")
            fig_pie.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#EAF3FF", legend_title_text="Category",
                margin=dict(l=10,r=10,t=55,b=10), height=350
            )
            st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})
            monthly_trend = m.copy()
            monthly_trend["date"] = pd.to_datetime(monthly_trend["date"], errors="coerce")
            monthly_trend = monthly_trend.groupby(monthly_trend["date"].dt.strftime("%d %b"))["price"].sum().reset_index()
            monthly_trend.columns = ["Day", "Spending"]
            fig_line = px.line(monthly_trend, x="Day", y="Spending", markers=True,
                               title="Spending trend this month", color_discrete_sequence=["#42dfc0"])
            fig_line.update_traces(line=dict(width=3), marker=dict(size=8),
                                  hovertemplate="%{x}<br>Spend: ₹%{y:,.0f}<extra></extra>")
            fig_line.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#EAF3FF", margin=dict(l=10,r=10,t=55,b=10), height=300,
                xaxis_title=None, yaxis_title="Spending (INR)"
            )
            st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})
    with right:
        st.subheader("Monthly spending target")
        st.session_state.budget = st.number_input("Set your budget (INR)", min_value=0, step=500, value=int(st.session_state.budget))
        if st.session_state.budget:
            used_ratio = spend / st.session_state.budget
            st.progress(min(used_ratio, 1.0), text=f"{used_ratio:,.1%} of budget used")
            st.metric("Budget remaining", money(max(st.session_state.budget-spend,0)))
            if used_ratio > 1:
                st.warning("You are over your budget. Review the purchase list to check that each price was entered correctly.")
        else: st.caption("Set a budget above ₹0 to track your spending.")
        st.markdown('<div class="info-card"><span class="pill">MINDFUL MOMENT</span><h3>Pause before checkout</h3><p>Do I need it? Will it last? Can I repair, borrow or reuse something instead?</p></div>',unsafe_allow_html=True)
    st.subheader("Quick actions")
    q1,q2,q3 = st.columns(3)
    if q1.button("＋ Add a purchase",use_container_width=True): go("Add purchase")
    if q2.button("↗ View analytics",use_container_width=True): go("Analytics")
    if q3.button("✦ Explore eco guide",use_container_width=True): go("Eco guide")
    with st.expander("What does everything in ShopImpact do?"):
        st.markdown("**Overview:** monthly summary and budget.  \n**Add purchase:** record an item and calculate an estimate.  \n**Analytics:** compare spending and estimated CO₂e.  \n**Eco guide:** explore practical lower-impact ideas and badges.  \n**Purchase history:** search, filter, delete and export your records.")

elif page == "Add purchase":
    intro("PURCHASE STUDIO", "Log a purchase", "Record an item you bought or plan to buy. The app estimates its impact and suggests more thoughtful options.")
    contextual_guide("Add purchase", [
        "Enter a product name so you can recognise the record later.",
        "Choose the closest category; this determines which educational factor is used.",
        "Enter the price in Indian rupees and select the purchase date.",
        "Choose Planned or Purchased. Mark the ethical checkbox only if you have checked the choice yourself.",
        "Press Calculate impact & save. The app stores the record in this active session and displays an estimate plus ideas."
    ], "The brand field and notes are optional. The ethical checkbox is self-reported, not independently verified.")
    with st.form("add_purchase",clear_on_submit=True):
        x,y = st.columns(2)
        with x:
            item = st.text_input("Product name",placeholder="e.g. Cotton T-shirt",help="A short name helps you recognise the item later.")
            category = st.selectbox("Product category",list(FACTORS),help="The category selects the educational multiplier used in the estimate.")
            brand = st.text_input("Brand / seller (optional)",placeholder="e.g. Local shop",help="Saved as entered; this does not verify brand claims.")
        with y:
            price = st.number_input("Price (INR)",min_value=1.0,value=1000.0,step=100.0,help="Enter the total amount in Indian rupees.")
            bought_on = st.date_input("Purchase date",value=today)
            status = st.selectbox("Status",["Planned","Purchased"],help="Choose whether you are considering the item or have already bought it.")
        ethical = st.checkbox("I have checked this is a more ethical / lower-impact choice",help="This is your own declaration. The app does not independently verify products.")
        notes = st.text_area("Notes (optional)",placeholder="Durability, repair options, why you chose it...")
        submit = st.form_submit_button("Calculate impact & save",use_container_width=True)
    if submit:
        if not item.strip(): st.error("Please enter a product name.")
        elif price > 10000000:
            st.error("Please check this price. For this student dashboard, enter a realistic item price in INR.")
        else:
            estimate = co2(price,category)
            st.session_state.purchases.append({"id":datetime.now().strftime("%Y%m%d%H%M%S%f"),"date":bought_on.isoformat(),"item":item.strip(),"category":category,"brand":brand.strip(),"price":float(price),"ethical":bool(ethical),"status":status,"co2e":estimate,"notes":notes.strip()})
            st.success(f"Saved! Estimated impact: {estimate:.3f} kg CO₂e.")
            st.info("This uses a simplified price × category-factor model for education. It is not a verified product lifecycle assessment.")
            st.subheader(f"Lower-impact ideas for {category}")
            for idea in IDEAS[category]: st.write("• "+idea)
    with st.expander("How is the CO₂e estimate calculated?"):
        st.latex(r"\text{Estimated CO₂e (kg)} = \text{Price (INR)} \times \text{Category factor}")
        st.write("The category factors are simplified educational multipliers, not measured emissions data for a particular product.")

elif page == "Analytics":
    intro("IMPACT ANALYTICS","Understand your patterns","Explore how purchases add up. Filter by category and year to focus your view.")
    contextual_guide("Analytics", [
        "Choose a category and year to filter your purchase records.",
        "The pie chart compares category shares; the line chart shows how spending changes over time.",
        "Hover over chart marks to see exact values.",
        "If there are no matching records, change the filters or add a purchase."
    ], "All footprint values use the app's simplified price × category-factor model.")
    if df.empty: st.info("No purchases yet. Add a purchase to unlock analytics.")
    else:
        f1,f2 = st.columns(2)
        with f1: cat = st.selectbox("Category",["All categories"]+sorted(df.category.unique().tolist()))
        with f2:
            years = sorted(pd.to_datetime(df.date).dt.year.dropna().unique().tolist())
            year = st.selectbox("Year",years,index=len(years)-1)
        v=df.copy(); v["date_dt"]=pd.to_datetime(v.date,errors="coerce"); v=v[v.date_dt.dt.year==year]
        if cat!="All categories": v=v[v.category==cat]
        a,b,c=st.columns(3); a.metric("Total spending",money(v.price.sum())); b.metric("Estimated CO₂e",f"{v.co2e.sum():.2f} kg"); c.metric("Records",len(v))
        if v.empty: st.info("No records match these filters.")
        else:
            spend_cat = v.groupby("category", as_index=False)["price"].sum()
            impact_cat = v.groupby("category", as_index=False)["co2e"].sum()
            chart_a, chart_b = st.columns(2)
            with chart_a:
                fig = px.pie(spend_cat, names="category", values="price", hole=.55,
                             title="Spending share by category", color_discrete_sequence=px.colors.sequential.Tealgrn)
                fig.update_traces(textposition="inside", textinfo="percent+label",
                                  hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}<extra></extra>")
                fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#EAF3FF",
                                  margin=dict(l=5,r=5,t=55,b=5), height=360)
                st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
            with chart_b:
                fig2 = px.pie(impact_cat, names="category", values="co2e", hole=.55,
                              title="Estimated CO₂e share", color_discrete_sequence=px.colors.sequential.Blues)
                fig2.update_traces(textposition="inside", textinfo="percent+label",
                                   hovertemplate="<b>%{label}</b><br>%{value:.3f} kg CO₂e<extra></extra>")
                fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#EAF3FF",
                                   margin=dict(l=5,r=5,t=55,b=5), height=360)
                st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar":False})
            monthly = v.assign(month=v.date_dt.dt.to_period("M").astype(str)).groupby("month", as_index=False)[["price","co2e"]].sum()
            fig3 = px.line(monthly, x="month", y="price", markers=True, title="Monthly spending trend",
                           color_discrete_sequence=["#42dfc0"])
            fig3.update_traces(line=dict(width=3), marker=dict(size=8),
                               hovertemplate="%{x}<br>Spend: ₹%{y:,.0f}<extra></extra>")
            fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#EAF3FF",
                               margin=dict(l=5,r=5,t=55,b=5), height=330, xaxis_title=None,
                               yaxis_title="Spending (INR)")
            st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar":False})
        st.caption("CO₂e values are educational estimates, not product-specific verified measurements.")

elif page == "Eco guide":
    intro("YOUR ECO GUIDE","Small choices add up","Practical ideas to help you buy thoughtfully, keep products in use and avoid unnecessary waste.")
    contextual_guide("Eco guide", [
        "Choose a product category to see practical ideas for buying, maintaining or reusing items.",
        "Use Show another tip to rotate through mindful-shopping reminders.",
        "Badges unlock when your session records meet the displayed milestones."
    ], "Eco tips are general suggestions. Choose options that are suitable for the product and your circumstances.")
    cat=st.selectbox("Choose a product category",list(IDEAS))
    st.subheader(f"Ideas for {cat}")
    for i,idea in enumerate(IDEAS[cat],1):
        st.markdown(f'<div class="info-card"><span class="pill">IDEA {i}</span><p style="margin:12px 0 0">{html.escape(idea)}</p></div>',unsafe_allow_html=True)
    st.subheader("Mindful shopping tip")
    st.markdown(f'<div class="info-card"><h3>✦ {html.escape(TIPS[st.session_state.tip % len(TIPS)])}</h3></div>',unsafe_allow_html=True)
    if st.button("Show another tip"): st.session_state.tip+=1; st.rerun()
    st.subheader("Your badges")
    n=len(df); e=int(df.ethical.sum()) if not df.empty else 0
    badge_data=[("🌱 First step",n>=1,"Log your first purchase."),("🧭 Mindful tracker",n>=5,"Log five purchases."),("♻️ Reuse explorer",(df.category=="Second-hand").any() if n else False,"Log a second-hand purchase."),("💚 Thoughtful choices",e>=3,"Mark three choices you have personally checked.")]
    cols=st.columns(4)
    for col,(name,unlocked,desc) in zip(cols,badge_data):
        with col:
            st.markdown(f'<div class="info-card"><h3>{name if unlocked else "🔒 "+name}</h3><p>{ "Unlocked" if unlocked else desc}</p></div>',unsafe_allow_html=True)

elif page == "Purchase history":
    intro("YOUR RECORDS","Purchase history","Find, review and manage your logged purchases. Export a copy whenever you need it.")
    if df.empty: st.info("Your history is empty. Add a purchase to get started.")
    else:
        f1,f2=st.columns(2)
        with f1: query=st.text_input("Search product or brand",placeholder="Type to search...")
        with f2: cat=st.selectbox("Category filter",["All categories"]+sorted(df.category.unique().tolist()))
        v=df.copy()
        if query:
            mask=v.item.astype(str).str.contains(query,case=False,na=False)|v.brand.astype(str).str.contains(query,case=False,na=False)
            v=v[mask]
        if cat!="All categories": v=v[v.category==cat]
        show=v[["date","item","category","brand","price","status","ethical","co2e"]].copy()
        show.columns=["Date","Product","Category","Brand / seller","Price (₹)","Status","Ethical choice","Est. CO₂e (kg)"]
        st.dataframe(show,use_container_width=True,hide_index=True)
        st.download_button("↓ Download filtered CSV",v.drop(columns=["id"]).to_csv(index=False).encode("utf-8-sig"),file_name="shopimpact_purchases.csv",mime="text/csv")
        st.caption("CSV opens in Excel or Google Sheets and contains the records matching your filters.")
        contextual_guide("Purchase history", [
            "Search by product name or brand to find a record.",
            "Use the category filter to narrow the table.",
            "Download filtered CSV to open the visible records in Excel or Google Sheets.",
            "Select a record and delete it if it was entered by mistake.",
            "Use Clear all records only when you really want to remove every record in this active session."
        ], "Deletion cannot be undone. Export a CSV backup before clearing records if you want to keep a copy.")
        st.subheader("Manage records")
        labels={r["id"]:f'{r["date"]} · {r["item"]} · {money(r["price"])}' for _,r in v.iterrows()}
        if labels:
            chosen=st.selectbox("Select a record",list(labels),format_func=lambda x:labels[x])
            if st.button("Delete selected record"):
                st.session_state.purchases=[r for r in st.session_state.purchases if r["id"]!=chosen]
                st.success("Record deleted."); st.rerun()
        with st.expander("Clear all records"):
            st.warning("This permanently clears all records in the current app session.")
            confirm=st.checkbox("I understand and want to clear all records")
            if st.button("Clear all purchases",disabled=not confirm):
                st.session_state.purchases=[]; st.rerun()

st.divider()
st.caption("ShopImpact · Conscious shopping, one decision at a time.  |  CO₂e figures are educational estimates.")
