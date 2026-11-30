# PayDash · Demo

PayDash is a payments-intelligence dashboard for an online checkout. It follows every payment attempt from the cart to the order and shows where money is lost: by gateway, method, UPI app, bank and failure reason, hour by hour.

**All data in this demo is synthetic.** The volumes, rates, customers, orders, agents and amounts are invented. The demo's snapshot was produced by running the real dashboard query over a generated dataset, so every tab works exactly as it does in production. Nothing is fetched from a server: the sample snapshot is embedded in `index.html`.

## What to look at

| Tab | What it answers |
|---|---|
| **Home · Insights** | Is the book healthy? Success rates, net revenue, where every attempt ended, and the findings worth acting on. |
| **Failures** | What failed, whose fault it was (customer or technical), and which hour or gateway moved. |
| **Deep dive** | Which UPI app, bank, card, method, amount band or reason is costing payments. Click a row to filter the whole dashboard to it. |
| **Checkout journey** | Where shoppers drop between cart, checkout, payment and order, by channel and payment mode. |
| **Refunds & double debits** | The refund backlog, turnaround times and possible double charges. |
| **Users** | People rather than attempts: who got through, who is still stuck, and follow-up lists. |
| **Hour / Day / Month, Trends** | Time series that compare like with like (same hour, same weekday). |
| **Revenue, Funnel, Build a view** | Captured revenue drill-downs, funnels, and a free-form pivot builder. |
| **Data & checks** | The audits that prove every tab reconciles with every other. |

Things to try:
- Use the filter bar (stack, period, gateway, method, UPI app or bank, reason). Every tab follows it, and controls that don't apply to a tab are greyed out with the reason.
- Press `Ctrl K` to search for a view or a question.
- Switch to dark mode from the `⋯` menu.
- On 26 Nov at 13:00–15:00 the data contains an invented gateway outage. See how the hourly views and insights flag it.

## Run it

**Locally:** open `index.html` in Chrome, Edge, Firefox or Safari. No server or install is needed.

**GitHub Pages (recommended for sharing):**
1. Push these files to a GitHub repository.
2. Open *Settings → Pages*, set the source to the `main` branch and the root folder, and save.
3. The dashboard is then served at `https://<user>.github.io/<repo>/`.

**Streamlit Community Cloud:**
1. Push these files to a GitHub repository.
2. Go to share.streamlit.io, choose *New app*, and pick the repository with `streamlit_app.py` as the entry file.

`streamlit_app.py` serves the same `index.html` inside the Streamlit page.

## Files

| File | Purpose |
|---|---|
| `index.html` | The complete dashboard with the sample snapshot built in (about 2 MB). |
| `streamlit_app.py`, `requirements.txt` | Optional Streamlit wrapper. |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are. |

The refresh and rebuild buttons are switched off in this copy. In production they reload the snapshot, which an hourly job rebuilds from the payments database.
