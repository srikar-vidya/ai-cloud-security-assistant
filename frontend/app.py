import sys
import os
import json
import streamlit as st

# Add project root to Python path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from src.core.requirements_parser import RequirementParser
from src.core.architecture_decision_engine import ArchitectureDecisionEngine
from src.core.terraform_generator import TerraformGenerator
from src.core.cost_estimator import CostEstimator


def load_css():
    st.markdown("""
    <style>
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
        background-color: #fefefe;
        color: #000000;
    }

    h1 {
        font-size: 3rem;
        font-weight: 900;
        border: 4px solid black;
        padding: 16px;
        box-shadow: 8px 8px 0px black;
        background: #ffd166;
    }

    textarea {
        border: 4px solid black !important;
        box-shadow: 6px 6px 0 black !important;
        background: #ffffff !important;
    }

    button {
        border: 4px solid black !important;
        box-shadow: 6px 6px 0 black !important;
        background: #06d6a0 !important;
        color: black !important;
        font-weight: 800 !important;
        padding: 10px 20px !important;
    }

    button:hover {
        transform: translate(-2px, -2px);
        box-shadow: 8px 8px 0 black !important;
    }

    pre {
        border: 4px solid black;
        padding: 16px;
        box-shadow: 6px 6px 0 black;
        background: #f1f1f1;
    }

    .block-container {
        padding: 3rem 2rem;
    }

    h2, h3 {
        margin-top: 2rem !important;
        margin-bottom: 1rem !important;
    }

    .stTextArea {
        margin-bottom: 1.5rem !important;
    }

    .stButton {
        margin-bottom: 2rem !important;
    }

    [data-testid="stMetricValue"] {
        margin-bottom: 1.5rem !important;
    }
    </style>
    """, unsafe_allow_html=True)


st.set_page_config(page_title="AI Cloud Architect Assistant", layout="wide")
load_css()

st.title("☁️ AI Cloud Architect Assistant")
st.write("")
st.markdown(
    "**Describe what you want to build.**  \n"
    "We'll generate **secure, production-ready Terraform**."
)
st.write("")

user_input = st.text_area(
    "Your cloud requirement",
    placeholder="Example: Build a secure, low-cost backend API for 50k users",
    height=120
)

if st.button("Generate Architecture & Terraform"):
    if not user_input.strip():
        st.error("Please enter a requirement.")
    else:
        with st.spinner("Designing secure cloud architecture..."):
            parser = RequirementParser()
            raw_requirements = parser.parse(user_input)

            # ✅ SAFE JSON parsing
            requirements = json.loads(raw_requirements)

            # Normalize application_type
            requirements["application_type"] = (
                requirements["application_type"]
                .lower()
                .replace(" ", "_")
            )

            arch_engine = ArchitectureDecisionEngine()
            architecture = arch_engine.decide(requirements)

            cost_engine = CostEstimator()
            cost = cost_engine.estimate(architecture)

            tf_generator = TerraformGenerator()
            terraform_files = tf_generator.generate(architecture)

        st.write("")
        st.write("")
        st.subheader("📐 Architecture Decision")
        st.write("")
        st.json(architecture)

        st.write("")
        st.write("")
        st.subheader("💰 Cost Estimation")
        st.write("")
        st.json(cost)

        st.write("")
        st.write("")
        st.subheader("🧱 Terraform Code")
        st.write("")
        for filename, content in terraform_files.items():
            st.markdown(f"### {filename}")
            st.write("")
            st.code(content, language="hcl")
            st.write("")
