"""Pintu masuk untuk Streamlit: pakai MySQL jika ada di Secrets, jika tidak pakai CSV."""
import streamlit as st
from dashboard import run
from storage import CsvStorage, MySQLStorage

try:
    cfg = dict(st.secrets["mysql"])
except (FileNotFoundError, KeyError):  # tidak ada secrets, atau tidak ada bagian [mysql]
    cfg = None

if cfg is None:
    storage = CsvStorage()
else:
    try:
        storage = MySQLStorage(cfg)
    except Exception as e:
        st.error(f"Tidak bisa terhubung ke MySQL. Periksa server dan Secrets. Detail: {e}")
        st.stop()

run(storage)
