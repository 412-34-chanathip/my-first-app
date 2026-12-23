
import streamlit as st
import random
import time
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Chemistry Match",
    page_icon="⚛️",
    layout="centered"
)

# ---------------- ข้อมูลธาตุ ----------------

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

TOTAL = 10
POINTS = 10

# ---------------- ตกแต่ง ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#d9f0ff,#eadfff);
}
h1 {
    color: #1260bd;
    text-align: center;
}
.question {
    background: #d6edff;
    border: 4px solid #3b91df;
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: #17366b;
    margin: 20px 0;
}
.result {
    background: #e6f6ff;
    border-radius: 18px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- เริ่มต้นระบบ ----------------

def initialize():
    defaults = {
        "screen": "menu",
        "mode": "",
        "questions": [],
        "current": 0,
        "score": 0,
        "correct": 0,
        "wrong": 0,
        "answered": False,
        "selected": None,
        "start_time": None,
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


# ---------------- สุ่มคำตอบ ----------------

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

    # ป้องกันเลขมวลซ้ำในโหมด mass
    if mode == "mass":
        unique = {}

        for element in pool:
            unique.setdefault(element[2], element)

        pool = list(unique.values())

    st.session_state.mode = mode
    st.session_state.questions = random.sample(
        pool, TOTAL
    )

    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.answered = False
    st.session_state.selected = None

    st.session_state.start_time = time.time()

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

    if st.session_state.current >= TOTAL:

        st.session_state.final_time = int(
            time.time() - st.session_state.start_time
        )

        st.session_state.screen = "result"

    else:

        make_options()

    st.rerun()


# ==================================================
#                    หน้าเมนู
# ==================================================

if st.session_state.screen == "menu":

    st.title("⚛️ Chemistry Match")

    st.subheader("เกมจับคู่ธาตุเคมี")

    st.write("สุ่มธาตุ 10 ตัวจาก 20 ธาตุแรก")

    st.write("เลือกโหมดเกมที่ต้องการ")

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


# ==================================================
#                    หน้าเกม
# ==================================================

elif st.session_state.screen == "game":

    # อัปเดตหน้าจอทุก 1 วินาที
    if not st.session_state.answered:
        st_autorefresh(
            interval=1000,
            key="game_timer"
        )

    elapsed = int(
        time.time() - st.session_state.start_time
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "⏱ เวลา",
        format_time(elapsed)
    )

    col2.metric(
        "⭐ คะแนน",
        st.session_state.score
    )

    col3.metric(
        "ข้อ",
        f"{st.session_state.current + 1}/{TOTAL}"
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
        f'<div class="question">{question}</div>',
        unsafe_allow_html=True
    )

    st.write("### เลือกคำตอบ")

    cols = st.columns(2)

    for i, option in enumerate(
        st.session_state.options
    ):

        with cols[i % 2]:

            if st.button(
                option[1],
                key=f"answer_{st.session_state.current}_{i}",
                use_container_width=True,
                disabled=st.session_state.answered
            ):

                check_answer(option[1])
                st.rerun()

    # แสดงผลการตอบ

    if st.session_state.answered:

        if st.session_state.selected == item[1]:

            st.success("✅ ถูกต้อง! +10 คะแนน")

        else:

            st.error(
                f"❌ คำตอบที่ถูกต้องคือ {item[1]}"
            )

        if st.button(
            "ข้อต่อไป ➜",
            type="primary",
            use_container_width=True
        ):

            next_question()

    if st.button("🏠 กลับเมนู"):

        st.session_state.screen = "menu"
        st.rerun()


# ==================================================
#                    หน้าสรุปผล
# ==================================================

elif st.session_state.screen == "result":

    st.title("🏆 จบเกมแล้ว!")

    st.subheader("สรุปผลการเล่น")

    st.markdown(
        '<div class="result">',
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
