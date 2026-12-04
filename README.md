# ShopImpact – Conscious Shopping Dashboard

**Tagline:** Shop smarter. Live greener.

A Python + Streamlit educational dashboard for recording planned/completed purchases, estimating CO₂ impact using the assignment's price × multiplier model, viewing monthly summaries, earning eco badges and exploring greener alternatives.

## Features
- Inputs: product type, brand/seller, price and date.
- Live estimated CO₂e calculation.
- Monthly spending, CO₂ impact, purchase count and ethical-choice metrics.
- Eco badges: Low Impact Shopper, Ethical Choice Champion, Mindful Planner and Reuse Champion.
- Greener alternatives by product category.
- Turtle-style leaf graphic in the web app.
- Eco tips, high-contrast theme, purchase history and CSV export.

## Files
- `app.py` – Streamlit app.
- `requirements.txt` – dependencies.
- `turtle_art.py` – actual Python Turtle artwork (run locally).
- `DESIGN_PLAN.md` – problem, users and design plan.
- `TEST_PLAN.md` – test cases and feedback template.
- `SUBMISSION_TEMPLATE.md` – final submission checklist.

## Run locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Run the genuine Turtle drawing locally with:
```bash
python turtle_art.py
```

## Deploy
Upload all project files to a GitHub repository. In Streamlit Community Cloud, connect the repository, select `app.py` as the main file and deploy. Test the public URL after deployment.

## CO₂ estimate limitation
The brief specifies price × multiplier. This prototype uses illustrative category multipliers in kg CO₂e per INR to make the app functional. They are **not verified product-level carbon factors** and must not be presented as scientific measurements. Before final submission, research reliable region-appropriate factors, cite the sources and update `PRODUCT_FACTORS` in `app.py`.

## Data and privacy
Purchase records currently live in Streamlit session state and may reset when a session restarts. Do not enter sensitive personal or payment information.

## Academic honesty
Study and personalize the code, test it yourself, add real screenshots and user feedback, and follow your school's rules for acknowledging AI assistance.
