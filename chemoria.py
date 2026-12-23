
import streamlit as st
import random
import time

st.set_page_config(
    page_title="Chemistry Match",
    page_icon="⚛️",
    layout="centered"
)

# =====================================
# ข้อมูลธาตุ 20 ตัวแรก
# =====================================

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

# =====================================
# ข้อมูลสมบัติของธาตุ
# =====================================

ELEMENT_INFO = {
    "H": {
        "type": "อโลหะ",
        "state": "ก๊าซ",
        "color": "ไม่มีสี",
        "property": "เป็นธาตุที่เบาที่สุด ติดไฟได้ และเป็นองค์ประกอบของน้ำ",
        "use": "ใช้ผลิตแอมโมเนียและเป็นเชื้อเพลิง"
    },
    "He": {
        "type": "ก๊าซมีตระกูล",
        "state": "ก๊าซ",
        "color": "ไม่มีสี",
        "property": "มีความเฉื่อยทางเคมี ไม่ติดไฟ และมีความหนาแน่นต่ำ",
        "use": "ใช้เติมลูกโป่งและใช้ในระบบทำความเย็น"
    },
    "Li": {
        "type": "โลหะแอลคาไล",
        "state": "ของแข็ง",
        "color": "สีเงิน",
        "property": "เป็นโลหะที่เบามากและทำปฏิกิริยากับน้ำ",
        "use": "ใช้ผลิตแบตเตอรี่ลิเทียม"
    },
    "Be": {
        "type": "โลหะแอลคาไลน์เอิร์ท",
        "state": "ของแข็ง",
        "color": "สีเทาเงิน",
        "property": "แข็ง น้ำหนักเบา และมีจุดหลอมเหลวสูง",
        "use": "ใช้ในวัสดุผสมสำหรับอากาศยาน"
    },
    "B": {
        "type": "กึ่งโลหะ",
        "state": "ของแข็ง",
        "color": "น้ำตาลดำ",
        "property": "มีสมบัติระหว่างโลหะและอโลหะ",
        "use": "ใช้ผลิตแก้วทนความร้อน"
    },
    "C": {
        "type": "อโลหะ",
        "state": "ของแข็ง",
        "color": "ดำหรือใส",
        "property": "มีหลายรูปแบบ เช่น เพชรและแกรไฟต์",
        "use": "เป็นองค์ประกอบสำคัญของสิ่งมีชีวิต"
    },
    "N": {
        "type": "อโลหะ",
        "state": "ก๊าซ",
        "color": "ไม่มีสี",
        "property": "เป็นองค์ประกอบประมาณ 78% ของอากาศ",
        "use": "ใช้ผลิตปุ๋ยและแอมโมเนีย"
    },
    "O": {
        "type": "อโลหะ",
        "state": "ก๊าซ",
        "color": "ไม่มีสี",
        "property": "จำเป็นต่อการหายใจและช่วยในการเผาไหม้",
        "use": "ใช้ทางการแพทย์และอุตสาหกรรม"
    },
    "F": {
        "type": "ฮาโลเจน",
        "state": "ก๊าซ",
        "color": "เหลืองอ่อน",
        "property": "มีปฏิกิริยาทางเคมีสูงมาก",
        "use": "สารประกอบฟลูออไรด์ใช้ในผลิตภัณฑ์ดูแลฟัน"
    },
    "Ne": {
        "type": "ก๊าซมีตระกูล",
        "state": "ก๊าซ",
        "color": "ไม่มีสี",
        "property": "เฉื่อยทางเคมีและให้แสงสีส้มแดงเมื่อถูกกระตุ้น",
        "use": "ใช้ในป้ายไฟนีออน"
    },
    "Na": {
        "type": "โลหะแอลคาไล",
        "state": "ของแข็ง",
        "color": "สีเงิน",
        "property": "เป็นโลหะอ่อนและทำปฏิกิริยากับน้ำอย่างรุนแรง",
        "use": "สารประกอบโซเดียมใช้ทำเกลือแกง"
    },
    "Mg": {
        "type": "โลหะแอลคาไลน์เอิร์ท",
        "state": "ของแข็ง",
        "color": "สีเงิน",
        "property": "น้ำหนักเบาและเผาไหม้ให้แสงสีขาวสว่าง",
        "use": "ใช้ผลิตโลหะผสมน้ำหนักเบา"
    },
    "Al": {
        "type": "โลหะ",
        "state": "ของแข็ง",
        "color": "สีเงิน",
        "property": "น้ำหนักเบา นำไฟฟ้าและทนการกัดกร่อน",
        "use": "ใช้ทำกระป๋องและเครื่องบิน"
    },
    "Si": {
        "type": "กึ่งโลหะ",
        "state": "ของแข็ง",
        "color": "เทาเข้ม",
        "property": "เป็นสารกึ่งตัวนำไฟฟ้า",
        "use": "ใช้ผลิตชิปคอมพิวเตอร์และแผงโซลาร์เซลล์"
    },
    "P": {
        "type": "อโลหะ",
        "state": "ของแข็ง",
        "color": "มีหลายรูปแบบ",
        "property": "มีหลายอัญรูป เช่น ฟอสฟอรัสขาวและแดง",
        "use": "ใช้ผลิตปุ๋ย"
    },
    "S": {
        "type": "อโลหะ",
        "state": "ของแข็ง",
        "color": "เหลือง",
        "property": "เป็นของแข็งเปราะและไม่ละลายน้ำ",
        "use": "ใช้ผลิตกรดซัลฟิวริก"
    },
    "Cl": {
        "type": "ฮาโลเจน",
        "state": "ก๊าซ",
        "color": "เหลืองอมเขียว",
        "property": "มีปฏิกิริยาสูง เป็นพิษ และมีกลิ่นฉุน",
        "use": "สารประกอบคลอรีนใช้ฆ่าเชื้อในน้ำ"
    },
    "Ar": {
        "type": "ก๊าซมีตระกูล",
        "state": "ก๊าซ",
        "color": "ไม่มีสี",
        "property": "มีความเฉื่อยทางเคมี",
        "use": "ใช้ในหลอดไฟและงานเชื่อม"
    },
    "K": {
        "type": "โลหะแอลคาไล",
        "state": "ของแข็ง",
        "color": "สีเงิน",
        "property": "เป็นโลหะอ่อนและทำปฏิกิริยากับน้ำอย่างรุนแรง",
        "use": "สารประกอบโพแทสเซียมใช้ทำปุ๋ย"
    },
    "Ca": {
        "type": "โลหะแอลคาไลน์เอิร์ท",
        "state": "ของแข็ง",
        "color": "สีเทาเงิน",
        "property": "เป็นองค์ประกอบสำคัญของกระดูกและฟัน",
        "use": "สารประกอบแคลเซียมใช้ทำปูนซีเมนต์"
    }
}

TOTAL = 10

# =====================================
# ตกแต่งเว็บไซต์
# =====================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#d9f0ff,#eadfff);
}

h1 {
    color: #1260bd;
    text-align: center;
}

h2, h3 {
    color: #245b9b;
}

.element-card {
    background: #d6edff;
    border: 3px solid #3b91df;
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    margin: 15px 0;
}

.element-symbol {
    font-size: 55px;
    font-weight: bold;
    color: #17366b;
}

.info-card {
    background: #ffffff;
    border-radius: 15px;
    padding: 18px;
    margin: 10px 0;
    border: 1px solid #c8dcf5;
}

div.stButton > button {
    border-radius: 14px;
    min-height: 50px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# ระบบ Session
# =====================================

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


# =====================================
# ฟังก์ชันพื้นฐาน
# =====================================

def format_time(seconds):

    minutes = seconds // 60
    secs = seconds % 60

    return f"{minutes:02d}:{secs:02d}"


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


# =====================================
# เริ่มเกม
# =====================================

def start_game(mode):

    pool = ELEMENTS[:]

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


# =====================================
# ตรวจคำตอบ
# =====================================

def check_answer(name):

    if st.session_state.answered:
        return

    item = st.session_state.questions[
        st.session_state.current
    ]

    st.session_state.selected = name
    st.session_state.answered = True

    if name == item[1]:

        st.session_state.score += 10
        st.session_state.correct += 1

    else:

        st.session_state.wrong += 1


# =====================================
# ข้อต่อไป
# =====================================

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


# =====================================
# ระบบจับเวลาอัปเดตทุกวินาที
# =====================================

@st.fragment(run_every="1s")
def timer_display():

    elapsed = int(
        time.time() - st.session_state.start_time
    )

    st.metric("⏱ เวลาที่ใช้", format_time(elapsed))


# =====================================
# หัวเว็บไซต์
# =====================================

st.title("⚛️ Chemistry Match")
st.caption("เกมเรียนรู้และจับคู่ธาตุเคมี")

# =====================================
# หน้าเมนูหลัก
# =====================================

if st.session_state.screen == "menu":

    st.subheader("🏠 เมนูหลัก")

    st.write("ยินดีต้อนรับสู่เกม Chemistry Match")

    st.divider()

    if st.button(
        "📚 เรียนรู้สมบัติของธาตุ",
        use_container_width=True
    ):

        st.session_state.screen = "learning"
        st.rerun()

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


# =====================================
# หน้าเรียนรู้
# =====================================

elif st.session_state.screen == "learning":

    st.subheader("📚 เรียนรู้สมบัติของธาตุ")

    st.write("เลือกธาตุที่ต้องการศึกษา")

    selected = st.selectbox(
        "เลือกธาตุ",
        ELEMENTS,
        format_func=lambda e: f"{ELEMENTS.index(e)+1}. {e[0]} - {e[1]}"
    )

    symbol, name, mass = selected

    info = ELEMENT_INFO[symbol]

    atomic_number = ELEMENTS.index(selected) + 1

    st.markdown(
        f"""
        <div class="element-card">
            <div class="element-symbol">{symbol}</div>
            <h2>{name}</h2>
            <p>เลขอะตอม {atomic_number}</p>
            <p>เลขมวลที่ใช้ในเกม {mass}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 🔬 ข้อมูลทั่วไป")

    st.markdown(
        f"""
        <div class="info-card">
            <b>ประเภท:</b> {info['type']}<br><br>
            <b>สถานะที่อุณหภูมิห้อง:</b> {info['state']}<br><br>
            <b>สี:</b> {info['color']}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 🧪 สมบัติสำคัญ")

    st.info(info["property"])

    st.markdown("### 💡 ประโยชน์")

    st.success(info["use"])

    st.divider()

    if st.button("🏠 กลับเมนูหลัก", use_container_width=True):

        st.session_state.screen = "menu"
        st.rerun()


# =====================================
# หน้าเกม
# =====================================

elif st.session_state.screen == "game":

    col1, col2 = st.columns(2)

    with col1:
        timer_display()

    with col2:
        st.metric(
            "⭐ คะแนน",
            st.session_state.score
        )

    st.progress(
        (st.session_state.current + 1) / TOTAL
    )

    st.write(
        f"ข้อที่ {st.session_state.current + 1} / {TOTAL}"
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
        <div class="element-card">
            <div class="element-symbol">{question}</div>
        </div>
        """,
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

            st.success("✅ ถูกต้อง! ได้รับ 10 คะแนน")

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

    if st.button("🏠 กลับเมนูหลัก"):

        st.session_state.screen = "menu"
        st.rerun()


# =====================================
# หน้าสรุปคะแนน
# =====================================

elif st.session_state.screen == "result":

    st.subheader("🏆 จบเกมแล้ว!")

    st.markdown("### สรุปผลการเล่น")

    st.metric(
        "⭐ คะแนนรวม",
        f"{st.session_state.score}/100"
    )

    st.metric(
        "✅ ตอบถูก",
        f"{st.session_state.correct}/10"
    )

    st.metric(
        "❌ ตอบผิด",
        st.session_state.wrong
    )

    st.metric(
        "⏱ เวลาที่ใช้",
        format_time(st.session_state.final_time)
    )

    st.divider()

    if st.button(
        "🔄 เล่นอีกครั้ง",
        use_container_width=True
    ):

        start_game(st.session_state.mode)

    if st.button(
        "🏠 กลับเมนูหลัก",
        use_container_width=True
    ):

        st.session_state.screen = "menu"
        st.rerun()
