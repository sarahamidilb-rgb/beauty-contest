#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 15:39:39 2025

@author: pp
"""

import streamlit as st
import requests
from datetime import datetime, timezone

# ---------------- CONFIG ----------------
APIDEFAULT = "https://script.google.com/macros/s/REPLACE_WITH_YOUR_EXEC/exec"
TITLE = "Beauty Contest – Reveal Portal"
REVEAL_OPEN_UTC = datetime(2025, 10, 21, 22, 0, 0, tzinfo=timezone.utc)
# ----------------------------------------


def now_utc():
    return datetime.now(timezone.utc)


def post_reveal(api, uniid, number, nonce):
    payload = {
        "kind": "reveal",
        "uniid": uniid,
        "number": number,
        "nonce": nonce,
    }
    r = requests.post(api, json=payload, timeout=15)
    return r.status_code, r.text


# -------------- STREAMLIT APP --------------
def main():
    st.set_page_config(
        page_title=TITLE,
        page_icon="🎯",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    # --- Basic styling ---
    st.markdown(
        """
        <style>
        .main {
            background: radial-gradient(circle at top left, #1f2933 0, #020617 55%);
            color: #f9fafb;
        }
        .stApp {
            background: transparent;
        }
        .title-box {
            padding: 1.2rem 1.6rem;
            border-radius: 0.75rem;
            background: linear-gradient(120deg, rgba(59,130,246,0.25), rgba(236,72,153,0.18));
            border: 1px solid rgba(148,163,184,0.6);
            box-shadow: 0 18px 45px rgba(15,23,42,0.60);
        }
        .info-pill {
            display: inline-block;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            border: 1px solid rgba(148,163,184,0.7);
            color: #e5e7eb;
            background: rgba(15,23,42,0.7);
        }
        .subtle-text {
            font-size: 0.87rem;
            color: #e5e7eb;
        }
        .warning-text {
            font-size: 0.85rem;
            color: #f97373;
        }
        </style>
        """,
        unsafe
