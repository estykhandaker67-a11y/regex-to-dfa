import streamlit as st
from regex_utils import add_concat, infix_to_postfix
from nfa import build_nfa
from dfa import nfa_to_dfa
from sim import simulate_dfa

# Import graphviz visualization functions
from visualization.visualize_nfa import visualize_nfa
from visualization.visualize_dfa import visualize_dfa

import os

st.title("Regex → NFA → DFA Converter & Simulator")

# Initialize session state for DFA + image paths
if "dfa" not in st.session_state:
    st.session_state.dfa = None
if "nfa_image" not in st.session_state:
    st.session_state.nfa_image = None
if "dfa_image" not in st.session_state:
    st.session_state.dfa_image = None

# =======================
# Regex Input
# =======================
regex = st.text_input("Enter Regular Expression")

if st.button("Convert to Automata"):
    try:
        # Convert regex → postfix
        explicit = add_concat(regex)
        postfix = infix_to_postfix(explicit)
        nfa = build_nfa(postfix)
        dfa = nfa_to_dfa(nfa)

        # Save DFA in session
        st.session_state.dfa = dfa

        # Generate NFA & DFA images
        nfa_img_path = "nfa_output"
        dfa_img_path = "dfa_output"

        visualize_nfa(nfa, nfa_img_path)
        visualize_dfa(dfa, dfa_img_path)

        # Graphviz generates .png
        st.session_state.nfa_image = nfa_img_path + ".png"
        st.session_state.dfa_image = dfa_img_path + ".png"

        st.success("Conversion Successful!")
        st.write(f"Explicit: `{explicit}`")
        st.write(f"Postfix: `{postfix}`")

    except Exception as e:
        st.error(f"Error: {e}")

# =======================
# Show Visualizations
# =======================
st.subheader("NFA Visualization")
if st.session_state.nfa_image and os.path.exists(st.session_state.nfa_image):
    st.image(st.session_state.nfa_image, caption="Generated NFA")

st.subheader("DFA Visualization")
if st.session_state.dfa_image and os.path.exists(st.session_state.dfa_image):
    st.image(st.session_state.dfa_image, caption="Generated DFA")

# =======================
# Testing Section
# =======================
st.subheader("Test a String")

test_string = st.text_input("Enter string to test")

if st.button("Simulate"):
    if st.session_state.dfa is None:
        st.error("Convert the regex first!")
    else:
        result = simulate_dfa(st.session_state.dfa, test_string)
        if result:
         st.success("ACCEPT")
        else:
         st.error("REJECT")

