
import streamlit as st
import joblib
import re
import html

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="GenZ Slang Translator",
    page_icon="🔥",
    layout="centered"
)

# ---------------- LOAD DICTIONARY ----------------

@st.cache_resource
def load_dictionary():
    saved_model = joblib.load("genz_slang_model.pkl")
    return saved_model["dictionary"]


slang_dictionary = load_dictionary()

reverse_dictionary = {
    slang: normal
    for normal, slang in slang_dictionary.items()
}

# ---------------- SESSION STATE ----------------

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None

if "selected_slang" not in st.session_state:
    st.session_state.selected_slang = None


def clear_result():
    st.session_state.result = None


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #1e1b4b, #312e81);
    color: white;
}

.main .block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: white !important;
}

/* Main title */

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #c4b5fd;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Project Overview */

.project-info {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(196,181,253,0.25);
    border-radius: 18px;
    padding: 22px;
    margin: 25px 0;
}

.project-info-title {
    font-size: 13px;
    color: #c4b5fd;
    font-weight: bold;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.info-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
}

.info-item {
    background: rgba(255,255,255,0.06);
    padding: 16px;
    border-radius: 12px;
}

.info-value {
    font-size: 20px;
    font-weight: 800;
    color: white;
}

.info-label {
    color: #c4b5fd;
    font-size: 12px;
    margin-top: 5px;
}

.tech-stack {
    text-align: center;
    color: #c4b5fd;
    margin-top: 18px;
    font-size: 13px;
}

/* Section cards */

.section-card {
    background: rgba(255,255,255,0.06);
    padding: 22px;
    border-radius: 18px;
    border: 1px solid rgba(196,181,253,0.2);
    margin-bottom: 20px;
}

/* Translation result */

.result-card {
    background: linear-gradient(135deg, #312e81, #581c87);
    padding: 35px 20px;
    border-radius: 22px;
    text-align: center;
    border: 1px solid #a78bfa;
    margin-top: 25px;
    box-shadow: 0 10px 35px rgba(0,0,0,0.25);
}

.result-label {
    color: #c4b5fd;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 18px;
}

.result-word {
    color: white;
    font-size: 48px;
    font-weight: 800;
    letter-spacing: 2px;
    overflow-wrap: anywhere;
}

.result-footer {
    color: #ddd6fe;
    font-size: 14px;
    margin-top: 15px;
}

/* Buttons */

div.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #7c3aed, #9333ea);
    color: white;
    border-radius: 12px;
    border: none;
    height: 45px;
    font-weight: bold;
    transition: 0.3s;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #6d28d9, #7e22ce);
    color: white;
    border: 1px solid #c4b5fd;
}

/* Inputs */

.stSelectbox, .stTextInput {
    color: white;
}

/* History */

.history-card {
    background: rgba(255,255,255,0.07);
    padding: 14px;
    border-radius: 12px;
    margin-bottom: 10px;
    border-left: 4px solid #a78bfa;
}

/* Footer */

.footer {
    text-align: center;
    color: #c4b5fd;
    font-size: 13px;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🔥 GenZ Slang Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Speak less. Slay more. Translate smarter.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- PROJECT OVERVIEW ----------------

st.markdown(f"""
<div class="project-info">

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

</div>
""", unsafe_allow_html=True)

st.divider()


# ---------------- TRANSLATOR ----------------

st.header("🌐 Translator")

direction = st.selectbox(
    "Choose translation direction",
    [
        "Normal English → GenZ Slang",
        "GenZ Slang → Normal English"
    ],
    key="direction",
    on_change=clear_result
)

if direction == "Normal English → GenZ Slang":

    selected = st.selectbox(
        "Select a normal English phrase",
        list(slang_dictionary.keys()),
        key="normal_phrase",
        on_change=clear_result
    )

    result = slang_dictionary[selected]

else:

    selected = st.selectbox(
        "Select a GenZ slang",
        list(reverse_dictionary.keys()),
        key="slang_term",
        on_change=clear_result
    )

    result = reverse_dictionary[selected]


if st.button("🔥 Translate Now"):

    st.session_state.result = result

    st.session_state.history.append({
        "original": selected,
        "translated": result,
        "direction": direction
    })


# ---------------- RESULT CARD ----------------

if st.session_state.result:

    safe_result = html.escape(str(st.session_state.result))

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">
                ✨ TRANSLATION RESULT
            </div>

            <div class="result-word">
                {safe_result}
            </div>

            <div class="result-footer">
                Your GenZ translation is ready 🚀
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


st.divider()


# ---------------- SEARCHABLE DICTIONARY ----------------

st.header("📚 GenZ Slang Dictionary")

st.caption(
    f"Explore all {len(slang_dictionary)} available slang pairs."
)

search = st.text_input(
    "🔎 Search the dictionary",
    placeholder="Search BTW, LOL, RIZZ or a meaning..."
)

if search:

    suggestions = []

    search_text = search.lower().strip()

    for normal, slang in slang_dictionary.items():

        if (
            search_text in normal.lower()
            or search_text in slang.lower()
        ):

            suggestions.append((slang, normal))

    if suggestions:

        st.subheader("✨ Matching Suggestions")

        for slang, normal in suggestions[:8]:

            if st.button(
                f"🔥 {slang} → {normal}",
                key=f"dictionary_{slang}"
            ):

                st.session_state.selected_slang = slang
                st.rerun()

        if len(suggestions) > 8:

            st.caption(
                f"Showing 8 of {len(suggestions)} matches."
            )

    else:

        st.warning("No matching slang found. Try another search.")


# ---------------- SELECTED DICTIONARY MEANING ----------------

if st.session_state.selected_slang:

    selected_slang = st.session_state.selected_slang

    meaning = reverse_dictionary[selected_slang]

    safe_slang = html.escape(str(selected_slang))
    safe_meaning = html.escape(str(meaning))

    st.markdown(
        f"""
        <div class="result-card">

            <div class="result-label">
                📖 SLANG MEANING
            </div>

            <div class="result-word">
                {safe_slang}
            </div>

            <div class="result-footer">
                Meaning: {safe_meaning}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


st.divider()


# ---------------- TRANSLATION HISTORY ----------------

st.header("📜 Translation History")

if st.session_state.history:

    for item in reversed(st.session_state.history):

        original = html.escape(str(item["original"]))
        translated = html.escape(str(item["translated"]))

        st.markdown(
            f"""
            <div class="history-card">
                <b>{original}</b>
                &nbsp; → &nbsp;
                <b>{translated}</b>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("🗑️ Clear History"):

        st.session_state.history = []
        st.rerun()

else:

    st.info("Your translations will appear here.")


st.divider()


# ---------------- ABOUT THE PROJECT ----------------

st.header("💡 About the Project")

st.markdown("""
<div class="section-card">

    <h3>🔥 What is GenZ Slang Translator?</h3>

    <p>
        GenZ Slang Translator is an interactive web application
        that converts everyday English phrases into popular
        GenZ slang and translates slang back into normal English.
    </p>

    <p>
        It contains a collection of 100 unique slang pairs
        and provides a searchable dictionary to explore
        internet language.
    </p>

</div>
""", unsafe_allow_html=True)


# ---------------- HOW IT WORKS ----------------

st.header("⚙️ How It Works")

st.markdown("""
<div class="section-card">

    <h3>1️⃣ Text Preprocessing</h3>
    <p>
        Text is converted into lowercase, punctuation is removed,
        and extra spaces are cleaned.
    </p>

    <h3>2️⃣ Dictionary Matching</h3>
    <p>
        The application searches its stored dictionary
        to find the matching slang or English phrase.
    </p>

    <h3>3️⃣ Reverse Translation</h3>
    <p>
        A reverse dictionary allows users to translate
        GenZ slang back into normal English.
    </p>

    <h3>4️⃣ Display Result</h3>
    <p>
        The matched translation is displayed in an
        interactive result card.
    </p>

</div>
""", unsafe_allow_html=True)


# ---------------- TECHNOLOGY USED ----------------

st.header("💻 Technology Used")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="section-card">
        <h3>🐍 Python</h3>
        <p>Core programming language.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
        <h3>📦 Joblib</h3>
        <p>Stores and loads the slang dictionary.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="section-card">
        <h3>🌐 Streamlit</h3>
        <p>Builds the interactive web application.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
        <h3>🔤 Regex</h3>
        <p>Helps clean and preprocess text.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- PROJECT STATISTICS ----------------

st.header("📊 Project Statistics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Slang Pairs",
    len(slang_dictionary)
)

col2.metric(
    "Translation Modes",
    "2"
)

col3.metric(
    "Dictionary",
    "Searchable"
)


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    '<div class="footer">'
    'Made with Python & Streamlit ❤️<br>'
    'GenZ Slang Translator | 100 Unique Slang Pairs'
    '</div>',
    unsafe_allow_html=True
)
