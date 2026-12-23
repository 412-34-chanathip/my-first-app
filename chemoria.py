
import streamlit as st
import random
import time

st.set_page_config(
    page_title="Chemistry Match",
    page_icon="⚛️",
    layout="centered"
)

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
    border: 3px solid #3b91df;
    border-radius: 20px;
    padding: 35px;
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: #17366b;
}
</style>
""", unsafe_allow_html=True)


def init_game():
    st.session_state.screen = "menu"
    st.session_state.mode = ""
    st.session_state.questions = []
    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.answered = False
    st.session_state.start_time = 0
    st.session_state.options = []


if "screen" not in st.session_state:
    init_game()


def start_game(mode):
    pool = ELEMENTS[:]

    if mode == "mass":
        unique = {}
        for e in pool:
            unique.setdefault(e[2], e)
        pool = list(unique.values())

    st.session_state.mode = mode
    st.session_state.questions = random.sample(pool, 10)
    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.answered = False
    st.session_state.start_time = time.time()
    st.session_state.screen = "game"
    make_options()
    st.rerun()


def make_options():
    item = st.session_state.questions[
        st.session_state.current
    ]

    others = [
        e for e in ELEMENTS
        if e[1] != item[1]
    ]

    choices = random.sample(others, 3) + [item]
    random.shuffle(choices)

    st.session_state.options = choices


def check_answer(name):
    if st.session_state.answered:
        return

    item = st.session_state.questions[
        st.session_state.current
    ]

    st.session_state.answered = True
    st.session_state.selected = name

    if name == item[1]:
        st.session_state.score += 10
        st.session_state.correct += 1
    else:
        st.session_state.wrong += 1


def next_question():
    st.session_state.current += 1
    st.session_state.answered = False

    if st.session_state.current >= 10:
        st.session_state.screen = "result"
        st.session_state.final_time = int(
            time.time() - st.session_state.start_time
        )
    else:
        make_options()

    st.rerun()


def format_time(seconds):
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


# ---------------- MENU ----------------

if st.session_state.screen == "menu":

    st.title("⚛️ Chemistry Match")
    st.subheader("เกมจับคู่ธาตุเคมี")

    st.write("เลือกหมวดเกมที่ต้องการเล่น")

    if st.button("⚛️ จับคู่ตัวย่อธาตุ",
                 use_container_width=True):
        start_game("symbol")

    if st.button("🧪 จับคู่เลขมวล",
                 use_container_width=True):
        start_game("mass")


# ---------------- GAME ----------------

elif st.session_state.screen == "game":

    elapsed = int(
        time.time() - st.session_state.start_time
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("⏱ เวลา", format_time(elapsed))
    c2.metric("⭐ คะแนน", st.session_state.score)
    c3.metric(
        "ข้อ",
        f"{st.session_state.current + 1}/10"
    )

    item = st.session_state.questions[
        st.session_state.current
    ]

    if st.session_state.mode == "symbol":
        st.subheader("จับคู่ตัวย่อธาตุ")
        st.write("เลือกชื่อธาตุที่ตรงกับตัวย่อ")
        question = item[0]

    else:
        st.subheader("จับคู่เลขมวล")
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

    if st.session_state.answered:

        if st.session_state.selected == item[1]:
            st.success("✅ ถูกต้อง! +10 คะแนน")
        else:
            st.error(f"❌ คำตอบคือ {item[1]}")

        if st.button(
            "ข้อต่อไป ➜",
            type="primary",
            use_container_width=True
        ):
            next_question()

    if st.button("🏠 กลับเมนู"):
        st.session_state.screen = "menu"
        st.rerun()


# ---------------- RESULT ----------------

elif st.session_state.screen == "result":

    st.title("🏆 จบเกมแล้ว!")
    st.subheader("สรุปผลการเล่น")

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

    if st.button("🔄 เล่นอีกครั้ง",
                 use_container_width=True):
        start_game(st.session_state.mode)

    if st.button("🏠 กลับไปเลือกโหมด",
                 use_container_width=True):
        st.session_state.screen = "menu"
        st.rerun()
