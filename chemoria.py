
import streamlit as st
import random
import time

st.set_page_config(
    page_title="Chemistry Match",
    page_icon="⚛️",
    layout="centered"
)

# ---------------- ข้อมูลธาตุ 20 ตัวแรก ----------------

ELEMENTS = [
    ("H", "Hydrogen", 1),
    ("He", "Helium", 4),
    ("Li", "Lithium", 7),
    ("Be", "Beryllium", 9),
    ("B", "Boron", 11),
    ("C", "Carbon", 12),
    ("N", "Nitrogen", 14),
    ("O", "Oxygen", 16),
    ("F", "Fluorine", 19),
    ("Ne", "Neon", 20),
    ("Na", "Sodium", 23),
    ("Mg", "Magnesium", 24),
    ("Al", "Aluminium", 27),
    ("Si", "Silicon", 28),
    ("P", "Phosphorus", 31),
    ("S", "Sulfur", 32),
    ("Cl", "Chlorine", 35),
    ("Ar", "Argon", 40),
    ("K", "Potassium", 39),
    ("Ca", "Calcium", 40)
]

TOTAL_QUESTIONS = 10
POINTS = 10

# ---------------- CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #d9f0ff, #eadfff);
}
h1 {
    color: #1260bd;
    text-align: center;
}
.question-box {
    background: #d6edff;
    border: 4px solid #3b91df;
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    margin: 20px 0;
}
.question-text {
    font-size: 55px;
    font-weight: bold;
    color: #17366b;
}
.result-box {
    background: #e6f6ff;
    border-radius: 18px;
    padding: 20px;
}
div.stButton > button {
    border-radius: 14px;
    min-height: 55px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# ---------------- เริ่มต้น Session ----------------

def initialize():
    defaults = {
        "screen": "menu",
        "mode": "symbol",
        "questions": [],
        "current": 0,
        "score": 0,
        "correct": 0,
        "wrong": 0,
        "answered": False,
        "selected": None,
        "start_time": 0,
        "final_time": 0,
        "options": []
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize()


# ---------------- ฟังก์ชันเวลา ----------------

def format_time(seconds):
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"


# ---------------- สุ่มตัวเลือก ----------------

def make_options():
    item = st.session_state.questions[
        st.session_state.current
    ]

    others = [
        e for e in ELEMENTS
        if e[1] != item[1]
    ]

    choices = random.sample(others, 3)
    choices.append(item)
    random.shuffle(choices)

    st.session_state.options = choices


# ---------------- เริ่มเกม ----------------

def start_game(mode):
    pool = ELEMENTS[:]

    # ตัดเลขมวลที่ซ้ำออกในโหมดเลขมวล
    if mode == "mass":
        unique = {}
        for element in pool:
            unique.setdefault(element[2], element)
        pool = list(unique.values())

    st.session_state.mode = mode
    st.session_state.questions = random.sample(
        pool, TOTAL_QUESTIONS
    )

    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.answered = False
    st.session_state.selected = None
    st.session_state.start_time = time.time()
    st.session_state.final_time = 0
    st.session_state.screen = "game"

    make_options()
    st.rerun()


# ---------------- ตรวจคำตอบ ----------------

def check_answer(name):
    if st.session_state.answered:
        return

    item = st.session_state.questions[
        st.session_state.current
    ]

    st.session_state.selected = name
    st.session_state.answered = True

    if name == item[1]:
        st.session_state.score += POINTS
        st.session_state.correct += 1
    else:
        st.session_state.wrong += 1


# ---------------- ข้อต่อไป ----------------

def next_question():
    st.session_state.current += 1
    st.session_state.answered = False
    st.session_state.selected = None

    if st.session_state.current >= TOTAL_QUESTIONS:
        st.session_state.final_time = int(
            time.time() - st.session_state.start_time
        )
        st.session_state.screen = "result"
    else:
        make_options()

    st.rerun()


# ---------------- หน้าจอเกมพร้อมนาฬิกา ----------------

@st.fragment(run_every="1s")
def game_screen():

    elapsed = int(
        time.time() - st.session_state.start_time
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("⏱ เวลา", format_time(elapsed))
    col2.metric("⭐ คะแนน", st.session_state.score)
    col3.metric(
        "ข้อ",
        f"{st.session_state.current + 1}/{TOTAL_QUESTIONS}"
    )

    st.progress(
        (st.session_state.current + 1) / TOTAL_QUESTIONS
    )

    item = st.session_state.questions[
        st.session_state.current
    ]

    if st.session_state.mode == "symbol":
        st.subheader("⚛️ จับคู่ตัวย่อธาตุ")
        st.write("เลือกชื่อธาตุที่ตรงกับตัวย่อ")
        question = item[0]
    else:
        st.subheader("🧪 จับคู่เลขมวล")
        st.write("เลือกชื่อธาตุที่ตรงกับเลขมวล")
        question = str(item[2])

    st.markdown(
        f"""
        <div class="question-box">
            <div class="question-text">{question}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("### เลือกคำตอบ")

    cols = st.columns(2)

    for i, option in enumerate(st.session_state.options):
        with cols[i % 2]:
            if st.button(
                option[1],
                key=f"answer_{st.session_state.current}_{i}",
                use_container_width=True,
                disabled=st.session_state.answered
            ):
                check_answer(option[1])
                st.rerun()

    if st.session_state.answered:
        if st.session_state.selected == item[1]:
            st.success("✅ ถูกต้อง! +10 คะแนน")
        else:
            st.error(f"❌ คำตอบที่ถูกต้องคือ {item[1]}")

        label = (
            "🏆 ดูผลคะแนน"
            if st.session_state.current == TOTAL_QUESTIONS - 1
            else "ข้อต่อไป ➜"
        )

        if st.button(label, type="primary", use_container_width=True):
            next_question()

    if st.button("🏠 กลับเมนู"):
        st.session_state.screen = "menu"
        st.rerun()


# ==================================================
# หน้าหลัก
# ==================================================

st.title("⚛️ Chemistry Match")
st.caption("เกมจับคู่ธาตุเคมี")


# ---------------- เมนู ----------------

if st.session_state.screen == "menu":

    st.subheader("เลือกหมวดเกมที่ต้องการเล่น")
    st.write("สุ่มธาตุ 10 ตัวจาก 20 ธาตุแรก")

    if st.button(
        "⚛️ จับคู่ตัวย่อธาตุ",
        use_container_width=True
    ):
        start_game("symbol")

    if st.button(
        "🧪 จับคู่เลขมวล",
        use_container_width=True
    ):
        start_game("mass")


# ---------------- เกม ----------------

elif st.session_state.screen == "game":

    game_screen()


# ---------------- สรุปผล ----------------

elif st.session_state.screen == "result":

    st.subheader("🏆 จบเกมแล้ว!")

    st.markdown(
        '<div class="result-box">',
        unsafe_allow_html=True
    )

    st.metric(
        "⭐ คะแนนรวม",
        f"{st.session_state.score}/100"
    )

    st.write(
        f"✅ ตอบถูก: {st.session_state.correct}/10 ข้อ"
    )

    st.write(
        f"❌ ตอบผิด: {st.session_state.wrong} ข้อ"
    )

    st.write(
        "⏱ เวลาที่ใช้: "
        + format_time(st.session_state.final_time)
    )

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button(
        "🔄 เล่นอีกครั้ง",
        use_container_width=True
    ):
        start_game(st.session_state.mode)

    if st.button(
        "🏠 กลับไปเลือกโหมด",
        use_container_width=True
    ):
        st.session_state.screen = "menu"
        st.rerun()
