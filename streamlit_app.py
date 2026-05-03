import pathlib
import subprocess
import sys

import streamlit as st

st.set_page_config(page_title="Galaga Base Game", layout="centered")

st.title("Galaga Base Game")
st.write(
    "This Streamlit wrapper launches the Turtle window in a separate process. "
    "The game itself cannot render inside Streamlit."
)

script_path = pathlib.Path(__file__).with_name("Galaga-Base.py")

if "game_proc" not in st.session_state:
    st.session_state.game_proc = None

col1, col2 = st.columns(2)

with col1:
    if st.button("Launch game", type="primary"):
        if not script_path.exists():
            st.error("Galaga-Base.py not found.")
        elif st.session_state.game_proc and st.session_state.game_proc.poll() is None:
            st.warning("Game is already running.")
        else:
            st.session_state.game_proc = subprocess.Popen([sys.executable, str(script_path)])
            st.success("Game launched in a new window.")

with col2:
    if st.button("Stop game"):
        proc = st.session_state.game_proc
        if proc and proc.poll() is None:
            proc.terminate()
            st.session_state.game_proc = None
            st.success("Game stopped.")
        else:
            st.info("No running game to stop.")

st.divider()
st.caption("Tip: Use arrow keys in the Turtle window to play.")
