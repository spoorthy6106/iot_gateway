import streamlit as st
import requests
import pandas as pd
from typing import Dict, Any

API_BASE = st.secrets.get("API_BASE", "http://localhost:8000")


st.set_page_config(page_title="IoT Gateway Dashboard", layout="wide")

st.title("IoT Gateway Dashboard")

@st.cache_data
def get_channels():
    try:
        r = requests.get(f"{API_BASE}/channels/")
        r.raise_for_status()
        return r.json()
    except Exception as e:
        st.error(f"Failed to fetch channels: {e}")
        return []


def get_feeds(channel_id: str, results: int = 200):
    try:
        r = requests.get(f"{API_BASE}/channels/{channel_id}/feeds", params={"results": results})
        r.raise_for_status()
        return r.json().get("feeds", [])
    except Exception as e:
        st.error(f"Failed to fetch feeds: {e}")
        return []


channels = get_channels()
if not channels:
    st.warning("No channels available. Create some via the API.")

col1, col2 = st.columns([1, 3])
with col1:
    ch_names = {ch['name']: ch for ch in channels}
    sel_name = st.selectbox("Channel", options=[ch['name'] for ch in channels] if channels else [])
    if sel_name:
        sel = ch_names[sel_name]
    else:
        sel = None

with col2:
    if sel:
        st.subheader(f"Channel: {sel['name']}")
        st.write("Description:", sel.get('description'))
        fields = sel.get('fields', [])
        st.write(f"Fields: {', '.join([f['key'] for f in fields])}")

        feeds = get_feeds(sel['id'], results=500)
        if not feeds:
            st.info("No feeds yet for this channel")
        else:
            # Build DataFrame dynamically
            rows = []
            for f in reversed(feeds):
                row = {"timestamp": f.get('timestamp')}
                for k, v in f.get('fields', {}).items():
                    row[k] = v
                rows.append(row)

            df = pd.DataFrame(rows)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            df = df.set_index('timestamp')

            st.subheader("Latest values")
            latest = df.tail(1).T
            st.table(latest)

            st.subheader("Charts")
            for col in df.columns:
                st.line_chart(df[col])

    else:
        st.info("Select a channel to view feeds.")
