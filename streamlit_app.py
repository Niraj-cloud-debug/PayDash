"""PayDash demo on Streamlit: serves the self-contained dashboard page.

The dashboard is a single HTML file with its sample data built in, so the app
only has to hand that file to the browser. Nothing is fetched from anywhere.
"""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="PayDash · Demo", page_icon="📊", layout="wide",
                   initial_sidebar_state="collapsed")

# Let the dashboard use the whole window: hide Streamlit's own chrome and padding.
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

page = Path(__file__).parent / "index.html"
if hasattr(st, "iframe"):            # Streamlit 1.5x and later
    st.iframe(page, height=980)
else:                                # older Streamlit
    import streamlit.components.v1 as components
    components.html(page.read_text(encoding="utf-8"), height=980, scrolling=True)
