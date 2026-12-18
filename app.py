
import streamlit as st

st.set_page_config(
    page_title="Cyber Detective",
    page_icon="🔎",
    layout="wide"
)

# GAME CONFIGURATION
st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: #ffffff;
}
h1, h2, h3 {
    color: #38d9f5 !important;
}
.stButton button {
    background-color: #123047;
    color: white;
    border: 1px solid #38d9f5;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# GAME DATA
suspects = {
    "Alex Morgan": "Network Administrator",
    "Sarah Chen": "Research Scientist",
    "David Miller": "Security Officer",
    "Emma Wilson": "Data Analyst"
}

evidence = {
    "Server Log": "An unfamiliar account accessed the research folder.",
    "Strange Email": "A suspicious email was found in the laboratory.",
    "Access Report": "The report identifies the account used to open the file.",
    "Deleted File": "A deleted research file was recovered."
}

# SESSION STATE
if "collected" not in st.session_state:
    st.session_state.collected = []

if "interviewed" not in st.session_state:
    st.session_state.interviewed = []

if "decoded" not in st.session_state:
    st.session_state.decoded = False

if "result" not in st.session_state:
    st.session_state.result = None

# HEADER
st.title("🔎 CYBER DETECTIVE")
st.caption("DIGITAL INVESTIGATION UNIT | CASE 001")

st.divider()

st.header("📂 THE MISSING DATA")

st.write("""
A confidential research file has disappeared
from a fictional research laboratory.

Four employees had access to the system.

Your mission is to investigate the evidence,
question suspects and identify the culprit.
""")

# SIDEBAR
with st.sidebar:
    st.title("🕵️ Detective Dashboard")

    st.metric("Evidence collected", len(st.session_state.collected), " / 4")
    st.metric("Suspects interviewed", len(st.session_state.interviewed), " / 4")

    st.progress(len(st.session_state.collected) / 4)

    if st.button("Restart Game"):
        st.session_state.clear()
        st.rerun()

# EVIDENCE SECTION
st.header("🗂️ 1. Evidence Room")

for item, description in evidence.items():

    with st.expander("🔍 " + item):

        st.write(description)

        if item not in st.session_state.collected:

            if st.button("Collect Evidence", key=item):
                st.session_state.collected.append(item)
                st.rerun()

        else:
            st.success("Evidence collected!")

# DECODER SECTION
st.divider()
st.header("🔐 2. Secret Message Decoder")

st.write("A mysterious encrypted message was discovered:")

st.code("HDUW: WKH NHB LV LQ WKH VHUYHU")

answer = st.text_input("Enter the decoded message")

if st.button("Decode"):
    if answer.strip().lower() == "hint: the key is in the server":
        st.session_state.decoded = True
        st.success("Message decoded successfully!")
    else:
        st.error("Incorrect! Try again.")

if st.session_state.decoded:
    st.info("HINT: THE KEY IS IN THE SERVER")

# SUSPECT SECTION
st.divider()
st.header("👥 3. Suspect Interrogation")

for name, role in suspects.items():

    with st.expander(name):

        st.write("Position:", role)

        if name not in st.session_state.interviewed:

            if st.button("Interrogate", key="interview_" + name):
                st.session_state.interviewed.append(name)
                st.rerun()

        else:
            st.success("Interview completed.")

            if name == "Alex Morgan":
                st.write("I noticed an unusual login.")

            elif name == "Sarah Chen":
                st.write("I received a strange email.")

            elif name == "David Miller":
                st.write("The security system was offline.")

            else:
                st.write("I saw an unfamiliar account.")

# FINAL ACCUSATION
st.divider()
st.header("⚖️ 4. Final Investigation")

st.write("Who do you believe is responsible?")

choice = st.selectbox(
    "Select the suspect",
    ["Choose one"] + list(suspects.keys())
)

if st.button("Submit Final Accusation"):

    if choice == "Choose one":
        st.warning("Please select a suspect.")

    elif st.session_state.result is not None:
        st.warning("You have already completed this case.")

    elif choice == "Emma Wilson":
        score = (
            len(st.session_state.collected) * 10
            + len(st.session_state.interviewed) * 5
            + (20 if st.session_state.decoded else 0)
        )

        st.session_state.result = "solved"
        st.balloons()
        st.success("🎉 CASE SOLVED!")
        st.write("Emma Wilson was responsible.")
        st.metric("Your Score", score)

    else:
        st.session_state.result = "incorrect"
        st.error("Incorrect accusation!")
        st.write("The mystery remains unresolved.")

if st.session_state.result == "solved":
    st.success("Congratulations, Detective!")

elif st.session_state.result == "incorrect":
    st.warning("Restart the game to investigate again.")

# FOOTER
st.divider()
st.caption("CYBER DETECTIVE | PYTHON GAME | VERSION 1.0")
