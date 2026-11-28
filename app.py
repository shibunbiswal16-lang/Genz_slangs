
import streamlit as st
import joblib
import re
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="GenZ Slang Translator",
    page_icon="⚡",
    layout="wide"
)

# --------------------------------------------------
# LOAD MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():
    model = joblib.load("genz_slang_model.pkl")
    return model["dictionary"]

slang_dictionary = load_model()

reverse_dictionary = {
    slang: normal
    for normal, slang in slang_dictionary.items()
}

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None

if "selected_slang" not in st.session_state:
    st.session_state.selected_slang = None

# --------------------------------------------------
# TEXT CLEANING
# --------------------------------------------------

def clean_text(text):
    text = html.unescape(str(text))
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s']", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #100d24, #21113d, #100d24);
    color: white;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    color: #c4b5fd;
    font-size: 17px;
    margin-bottom: 30px;
}

.project-info-title {
    font-size: 19px;
    font-weight: bold;
    color: #c4b5fd;
    text-align: center;
    margin-bottom: 20px;
    letter-spacing: 2px;
}

.info-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 15px;
    margin-bottom: 18px;
}

.info-item {
    background: rgba(139, 92, 246, 0.12);
    border: 1px solid rgba(167, 139, 250, 0.3);
    border-radius: 14px;
    padding: 22px 10px;
    text-align: center;
    min-height: 110px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.info-value {
    font-size: 23px;
    font-weight: 800;
    color: #c4b5fd;
    overflow-wrap: anywhere;
}

.info-label {
    color: #ddd6fe;
    font-size: 13px;
    margin-top: 8px;
}

.tech-stack {
    text-align: center;
    color: #a78bfa;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-card {
    background: rgba(139, 92, 246, 0.10);
    border: 1px solid rgba(167, 139, 250, 0.25);
    border-radius: 15px;
    padding: 22px;
    margin-top: 15px;
    margin-bottom: 15px;
}

.result-card {
    background: linear-gradient(135deg, #3b1c68, #24113e);
    border: 1px solid #8b5cf6;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    margin-top: 20px;
}

.result-label {
    color: #c4b5fd;
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 2px;
}

.result-text {
    font-size: 30px;
    font-weight: 800;
    color: white;
    margin-top: 12px;
    overflow-wrap: anywhere;
}

.history-card {
    background: rgba(139, 92, 246, 0.10);
    border: 1px solid rgba(167, 139, 250, 0.25);
    border-radius: 10px;
    padding: 12px;
    margin-bottom: 10px;
}

div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #9333ea);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    border: 1px solid #c4b5fd;
    color: white;
}

h2, h3 {
    color: #ddd6fe;
}

@media (max-width: 700px) {
    .info-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .main-title {
        font-size: 34px;
    }

    .info-value {
        font-size: 18px;
    }
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="main-title">⚡ GenZ Slang Translator</div>
<div class="sub-title">
    Translate Normal English into GenZ Slang and back again!
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

st.markdown(f"""
<div class="project-info-title">
    PROJECT OVERVIEW
</div>

<div class="info-grid">

    <div class="info-item">
        <div class="info-value">{len(slang_dictionary)}</div>
        <div class="info-label">Slang Pairs</div>
    </div>

    <div class="info-item">
        <div class="info-value">02</div>
        <div class="info-label">Translation Modes</div>
    </div>

    <div class="info-item">
        <div class="info-value">Dictionary Matching</div>
        <div class="info-label">Translation Method</div>
    </div>

    <div class="info-item">
        <div class="info-value">Regex</div>
        <div class="info-label">Text Preprocessing</div>
    </div>

</div>

<div class="tech-stack">
    Python &nbsp; | &nbsp; Streamlit &nbsp; | &nbsp; Joblib
</div>
""", unsafe_allow_html=True)

st.divider()

# --------------------------------------------------
# TRANSLATOR
# --------------------------------------------------

st.subheader("🚀 Translate Your Text")

mode = st.selectbox(
    "Choose Translation Mode",
    [
        "Normal English → GenZ Slang",
        "GenZ Slang → Normal English"
    ]
)

if mode == "Normal English → GenZ Slang":
    options = list(slang_dictionary.keys())
    label = "Choose a Normal English phrase"
else:
    options = list(reverse_dictionary.keys())
    label = "Choose a GenZ slang word"

selected_word = st.selectbox(
    label,
    options,
    index=None,
    placeholder="Select a word or phrase..."
)

if st.button("✨ Translate Now"):
    if selected_word is None:
        st.warning("Please select a word first!")
    else:
        if mode == "Normal English → GenZ Slang":
            answer = slang_dictionary[selected_word]
        else:
            answer = reverse_dictionary[selected_word]

        st.session_state.result = answer

        st.session_state.history.insert(
            0,
            {
                "input": selected_word,
                "output": answer,
                "mode": mode
            }
        )

# --------------------------------------------------
# TRANSLATION RESULT
# --------------------------------------------------

if st.session_state.result:
    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">✨ TRANSLATION RESULT</div>
        <div class="result-text">{html.escape(st.session_state.result)}</div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# SEARCHABLE DICTIONARY
# --------------------------------------------------

st.divider()
st.subheader("📖 Searchable Slang Dictionary")

search_query = st.text_input(
    "Search slang or meaning",
    placeholder="Example: LOL or laughing..."
)

if search_query:
    query = clean_text(search_query)

    matches = []

    for normal, slang in slang_dictionary.items():
        if (
            query in clean_text(normal)
            or query in clean_text(slang)
        ):
            matches.append((normal, slang))

    if matches:
        st.write("### 🔍 Suggested Matches")

        for normal, slang in matches[:8]:
            if st.button(
                f"{slang.upper()}  →  {normal}",
                key=f"search_{slang}"
            ):
                st.session_state.selected_slang = (slang, normal)

        if st.session_state.selected_slang:
            slang, normal = st.session_state.selected_slang

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">SLANG MEANING</div>
                <div class="result-text">{html.escape(slang)}</div>
                <p style="color:#c4b5fd; font-size:18px;">
                    Means: {html.escape(normal)}
                </p>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.info("No matching slang found. Try another word.")

# --------------------------------------------------
# TRANSLATION HISTORY
# --------------------------------------------------

st.divider()
st.subheader("🕒 Translation History")

if st.session_state.history:

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.session_state.result = None
        st.rerun()

    for item in st.session_state.history:
        st.markdown(f"""
        <div class="history-card">
            <b style="color:#c4b5fd;">
                {html.escape(item['input'])}
            </b>
            <span style="color:white;"> → </span>
            <b style="color:#ffffff;">
                {html.escape(item['output'])}
            </b>
            <br>
            <small style="color:#a78bfa;">
                {html.escape(item['mode'])}
            </small>
        </div>
        """, unsafe_allow_html=True)

else:
    st.info("Your translation history will appear here.")

# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

st.divider()
st.subheader("📌 About the Project")

st.markdown("""
This GenZ Slang Translator helps users understand popular internet
abbreviations and GenZ expressions.

It uses a dictionary-based matching approach to translate between
Normal English and GenZ slang.

**Main Features:**
- Two-way translation
- Searchable slang dictionary
- Translation history
- Simple and interactive interface
""")

# --------------------------------------------------
# HOW IT WORKS
# --------------------------------------------------

st.subheader("⚙️ How It Works")

st.markdown("""
1. **Text Preprocessing:** Regex helps clean and standardize text.
2. **Dictionary Matching:** The selected phrase is matched against the dictionary.
3. **Reverse Translation:** A reverse dictionary supports the opposite direction.
4. **Display Result:** The translated expression is shown on the screen.
""")

# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

st.subheader("💻 Technologies Used")

st.markdown("""
- **Python:** Main programming language
- **Streamlit:** Web application framework
- **Joblib:** Loads the saved dictionary file
- **Regex:** Text preprocessing
""")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(f"""
<div class="project-info-title">
    PROJECT OVERVIEW
</div>

<div class="info-grid">
    <div class="info-item">
        <div class="info-value">{len(slang_dictionary)}</div>
        <div class="info-label">Slang Pairs</div>
    </div>

    <div class="info-item">
        <div class="info-value">02</div>
        <div class="info-label">Translation Modes</div>
    </div>

    <div class="info-item">
        <div class="info-value">Dictionary Matching</div>
        <div class="info-label">Translation Method</div>
    </div>

    <div class="info-item">
        <div class="info-value">Regex</div>
        <div class="info-label">Text Preprocessing</div>
    </div>
</div>

<div class="tech-stack">
    Python &nbsp; | &nbsp; Streamlit &nbsp; | &nbsp; Joblib
</div>
""", unsafe_allow_html=True)
