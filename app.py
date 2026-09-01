import streamlit as st

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Hey Maharani 👑",
    page_icon="💗",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #fff5f8, #ffe4ec, #fff8f0);
}

h1 {
    text-align: center;
    color: #d81b60;
    font-size: 48px;
}

.subtitle {
    text-align: center;
    font-size: 24px;
    color: #8e2450;
    margin-bottom: 10px;
}

.big-text {
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    color: #e91e63;
    margin: 20px;
}

.card {
    background-color: rgba(255,255,255,0.85);
    padding: 25px;
    border-radius: 20px;
    margin: 20px 0;
    box-shadow: 0px 5px 20px rgba(200,50,100,0.12);
}

.message {
    background: #fff8ee;
    border: 2px dashed #ff8fab;
    border-radius: 15px;
    padding: 25px;
    text-align: center;
    font-size: 21px;
    line-height: 1.8;
    color: #9c174b;
}

.terminal {
    background: #080808;
    color: #39ff14;
    padding: 25px;
    border-radius: 12px;
    font-family: monospace;
    font-size: 17px;
    line-height: 1.7;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.3);
}

.footer {
    text-align: center;
    color: #c2185b;
    font-size: 18px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------
if "heart_open" not in st.session_state:
    st.session_state.heart_open = False

if "selected_message" not in st.session_state:
    st.session_state.selected_message = None

if "terminal_open" not in st.session_state:
    st.session_state.terminal_open = False


# ---------------- HEADER ----------------

st.markdown(
    '<h1>Hey Maharani 👑</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Maharani se koi yaad aaya? 💕</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="big-text">Do you even know how cute you are? 😍</div>',
    unsafe_allow_html=True
)


# ---------------- STEP 1 ----------------

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("💗 Step 1: Open My Heart")

if st.button("💗 Open My Heart", use_container_width=True):
    st.session_state.heart_open = True

if st.session_state.heart_open:
    st.success("❤️ Heart opened successfully...")

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- STEP 2 ----------------

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("📏 Step 2: Measuring Your Cuteness")

st.write("Tap to measure your cuteness:")

cuteness = st.selectbox(
    "Choose your cuteness level:",
    [
        "50 / 100",
        "75 / 100",
        "90 / 100",
        "99 / 100",
        "100 / 100 (Full) 💯"
    ],
    index=4
)

if cuteness == "100 / 100 (Full) 💯":
    st.success("🎉 Result: Cuteness = 100/100 💯❤️")

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- STEP 3 ----------------

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("💌 Step 3: Choose One")

st.write("Tap any one button:")

messages = {
    1: "Hamesha khush raho 😊",
    2: "Aapka yaad hamesha ek special feel karata hai. 💗",
    3: "Alag baat hai aap nahi baat karogi, par mere liye hamesha khas rahogi. ❤️",
    4: "You are my last love forever. ❤️",
    5: "Last is dekhne ka ichha sapna hi rahega. 🥺"
}

cols = st.columns(5)

for i in range(1, 6):
    with cols[i - 1]:
        if st.button(f"{i} 💗", use_container_width=True):
            st.session_state.selected_message = i

if st.session_state.selected_message:

    number = st.session_state.selected_message

    st.markdown(
        f"""
        <div class="message">
        💗 <b>Your Message</b><br><br>
        {messages[number]}
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- STEP 4 ----------------

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("💻 Step 4: One More Message For You")

if st.button("💻 Open One More Message", use_container_width=True):
    st.session_state.terminal_open = True

if st.session_state.terminal_open:

    st.markdown(
        """
        <div class="terminal">

        ❤️ Aap apne ghar ya Vijay jii ya Alki jii ke hi pyari nahi,<br>
        Sesamba, Jehanabad, Bihar ya India ki nahi,<br>
        World ki bhi nahi... Universe ki sabse pyari ladki ho. 💗

        <br><br>

        Ham hamesha bas aapki pic dekh kar<br>
        man mana lete hain... aur kar bhi kya sakte hain. 😊

        <br><br>

        OK BYE 😄

        <br><br>

        Radhe Radhe 🙏✨

        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.markdown(
    '<div class="footer">Made with a little Python and a lot of feelings 💗</div>',
    unsafe_allow_html=True
)
