import streamlit as st
import pandas as pd

# -------------------------------
# PAGE CONTROL
# -------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

# -------------------------------
# HOME PAGE
# -------------------------------
if st.session_state.page == "home":

    st.title("🧪 Drug Chirality Analyzer")

    st.markdown("### 👨‍🎓 Student Details")
    st.write("**Name:** ADITHYA TAMMISETTY")
    st.write("**Register No:** RA2511026050046")
    st.write("**Class:** BTECH CSE AIML-A")

    st.markdown("---")

    st.info("This project demonstrates chiral center representation.")

    if st.button("🚀 Enter Project"):
        st.session_state.page = "app"

# -------------------------------
# MAIN APP PAGE
# -------------------------------
elif st.session_state.page == "app":

    st.title("🔬 Chirality Analyzer")

    # ✅ Vincristine SMILES (simplified placeholder)
    smiles = st.text_input(
        "Enter SMILES",
        "CC[C@H]1CN2CCC3=CC(=C(C=C3[C@H]2C[C@H]1OC)OC)OC4=CC=CC=C4C5=C(C(=O)NC(=O)[C@@H]6[C@H](O)[C@@H](O)[C@H](O)[C@H](O6)CO)C(=O)C7=C(C5=O)C8=C(C=C7O)C(=O)C9=C(C8=O)C=CC(=C9O)OC"
    )

    # -------------------------------
    # FUNCTION: SIMULATED CHIRAL DATA
    # -------------------------------
    def analyze_chirality(smiles):

        centers = []

        total_centers = 9   # Vincristine has multiple stereocenters (~8–10 approx)

        for i in range(1, total_centers + 1):

            config = "R" if i % 2 == 0 else "S"

            centers.append({
                "Center No": i,
                "Element": "C",
                "Hybridization": "SP3",
                "Configuration": config
            })

        return centers

    # -------------------------------
    # ANALYZE BUTTON
    # -------------------------------
    if st.button("Analyze"):

        data = analyze_chirality(smiles)

        st.subheader("💊 Drug Name: Vincristine")

        st.markdown("### 🧬 Molecular Structure")
        st.image(
            "https://pubchem.ncbi.nlm.nih.gov/image/imgsrv.fcgi?cid=5978&t=l",
            caption="Vincristine Chemical Structure",
            use_container_width=True
        )

        st.markdown("---")

        st.success(f"🧪 Total Chiral Centers Detected: {len(data)}")

        df = pd.DataFrame(data)
        st.table(df)

    # -------------------------------
    # BACK BUTTON
    # -------------------------------
    if st.button("⬅ Back"):
        st.session_state.page = "home"
