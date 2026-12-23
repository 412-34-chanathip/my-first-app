
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chemistry Match Game</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #d9f0ff, #e9dcff);
    color: #17366b;
    text-align: center;
}

.container {
    max-width: 950px;
    margin: 30px auto;
    padding: 20px;
}

.screen {
    display: none;
    background: white;
    padding: 30px;
    border-radius: 25px;
    box-shadow: 0 5px 20px #809acb55;
}

.screen.active {
    display: block;
}

h1 {
    color: #1260bd;
    font-size: 36px;
}

h2 {
    color: #275ca8;
}

button {
    border: none;
    border-radius: 15px;
    padding: 15px 25px;
    margin: 10px;
    font-size: 18px;
    font-weight: bold;
    cursor: pointer;
    transition: 0.2s;
}

button:hover {
    transform: scale(1.05);
}

.mode-btn {
    width: 80%;
    max-width: 400px;
    background: #bce5ff;
    color: #164c91;
    border: 3px solid #459ce8;
}

.mass-btn {
    background: #e4caff;
    border: 3px solid #a46bd9;
}

.start-btn {
    background: #70dc50;
    color: white;
    font-size: 22px;
}

.info {
    display: flex;
    justify-content: space-around;
    flex-wrap: wrap;
    background: #e8f4ff;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 20px;
    font-size: 18px;
    font-weight: bold;
}

.question-card {
    background: #d6edff;
    border: 4px solid #3b91df;
    border-radius: 20px;
    padding: 30px;
    margin: 20px auto;
    max-width: 400px;
}

.question {
    font-size: 55px;
    font-weight: bold;
    color: #164c91;
}

.answers {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    max-width: 600px;
    margin: auto;
}

.answer-btn {
    background: #f0e6ff;
    border: 3px solid #a77be0;
    color: #293e72;
    min-height: 85px;
}

.answer-btn:disabled {
    cursor: default;
    opacity: 0.8;
    transform: none;
}

.correct {
    background: #8ce58b !important;
    border-color: #36a64a !important;
}

.wrong {
    background: #ffaaaa !important;
    border-color: #e64b4b !important;
}

#feedback {
    font-size: 23px;
    font-weight: bold;
    margin: 20px;
    min-height: 30px;
}

.next-btn {
    background: #3187ed;
    color: white;
}

.result-box {
    background: #e6f6ff;
    border-radius: 20px;
    padding: 25px;
    margin: 20px;
    font-size: 22px;
    line-height: 2;
}

.restart-btn {
    background: #68d64c;
    color: white;
}

.menu-btn {
    background: #a67ae5;
    color: white;
}

.hidden {
    display: none;
}

@media(max-width:600px) {
    .container {
        padding: 10px;
    }

    .screen {
        padding: 15px;
    }

    h1 {
        font-size: 27px;
    }

    .answers {
        grid-template-columns: 1fr 1fr;
    }

    .question {
        font-size: 45px;
    }
}
</style>
</head>

<body>

<div class="container">

<!-- หน้า 1 เลือกโหมด -->
<section id="menuScreen" class="screen active">

    <h1>⚛️ Chemistry Match</h1>
    <h2>เกมจับคู่ธาตุเคมี</h2>

    <p>เลือกหมวดเกมที่ต้องการเล่น</p>

    <button class="mode-btn"
        onclick="startGame('symbol')">
        ⚛️ จับคู่ตัวย่อธาตุ
    </button>

    <br>

    <button class="mode-btn mass-btn"
        onclick="startGame('mass')">
        🧪 จับคู่เลขมวล
    </button>

</section>


<!-- หน้า 2 เกมจับคู่ -->
<section id="gameScreen" class="screen">

    <h1>⚛️ Chemistry Match</h1>

    <div class="info">
        <span>⏱ เวลา: <span id="timer">00:00</span></span>
        <span>⭐ คะแนน: <span id="score">0</span></span>
        <span>ข้อ: <span id="progress">1/5</span></span>
    </div>

    <h2 id="modeTitle">เกมจับคู่</h2>

    <p>เลือกการ์ดคำตอบที่ตรงกับโจทย์</p>

    <div class="question-card">
        <div id="question" class="question">H</div>
    </div>

    <div id="answers" class="answers"></div>

    <div id="feedback"></div>

    <button id="nextBtn"
        class="next-btn hidden"
        onclick="nextQuestion()">
        ข้อต่อไป ➜
    </button>

</section>


<!-- หน้า 3 สรุปผล -->
<section id="resultScreen" class="screen">

    <h1>🏆 จบเกมแล้ว!</h1>

    <h2>สรุปผลการเล่น</h2>

    <div class="result-box">

        ⭐ คะแนนรวม:
        <strong id="finalScore">0</strong> คะแนน

        <br>

        ✅ ตอบถูก:
        <strong id="correctCount">0</strong> / 5 ข้อ

        <br>

        ❌ ตอบผิด:
        <strong id="wrongCount">0</strong> ข้อ

        <br>

        ⏱ เวลาที่ใช้:
        <strong id="finalTime">00:00</strong>

    </div>

    <button class="restart-btn"
        onclick="replayGame()">
        🔄 เล่นอีกครั้ง
    </button>

    <button class="menu-btn"
        onclick="showMenu()">
        🏠 กลับไปเลือกโหมด
    </button>

</section>

</div>


<script>

// ข้อมูลธาตุและเลขมวล
// ใช้เลขมวลของไอโซโทปที่พบได้ทั่วไป

const elements = [
    {symbol:"H", name:"Hydrogen", mass:1},
    {symbol:"He", name:"Helium", mass:4},
    {symbol:"Li", name:"Lithium", mass:7},
    {symbol:"Be", name:"Beryllium", mass:9},
    {symbol:"B", name:"Boron", mass:11},
    {symbol:"C", name:"Carbon", mass:12},
    {symbol:"N", name:"Nitrogen", mass:14},
    {symbol:"O", name:"Oxygen", mass:16},
    {symbol:"F", name:"Fluorine", mass:19},
    {symbol:"Ne", name:"Neon", mass:20}
];

let mode = "";
let questions = [];
let current = 0;
let score = 0;
let correct = 0;
let wrong = 0;
let startTime = 0;
let timerInterval = null;
let elapsed = 0;
let answered = false;

const totalQuestions = 5;
const pointsPerQuestion = 10;


// เปลี่ยนหน้าจอ
function showScreen(id) {

    document.querySelectorAll(".screen")
        .forEach(screen => screen.classList.remove("active"));

    document.getElementById(id)
        .classList.add("active");
}


// สุ่มข้อมูล
function shuffle(array) {

    return [...array].sort(() => Math.random() - 0.5);

}


// เริ่มเกม
function startGame(selectedMode) {

    mode = selectedMode;

    score = 0;
    correct = 0;
    wrong = 0;
    current = 0;
    elapsed = 0;

    questions = shuffle(elements).slice(0, totalQuestions);

    document.getElementById("modeTitle").innerText =
        mode === "symbol"
        ? "⚛️ จับคู่ตัวย่อธาตุ"
        : "🧪 จับคู่เลขมวล";

    document.getElementById("score").innerText = score;

    showScreen("gameScreen");

    startTimer();

    showQuestion();

}


// จับเวลา
function startTimer() {

    clearInterval(timerInterval);

    startTime = Date.now();

    timerInterval = setInterval(() => {

        elapsed = Math.floor((Date.now() - startTime) / 1000);

        document.getElementById("timer").innerText =
            formatTime(elapsed);

    }, 1000);

}


// แปลงเวลา
function formatTime(seconds) {

    let min = Math.floor(seconds / 60);
    let sec = seconds % 60;

    return String(min).padStart(2, "0") + ":" +
           String(sec).padStart(2, "0");

}


// แสดงโจทย์
function showQuestion() {

    answered = false;

    document.getElementById("progress").innerText =
        (current + 1) + "/" + totalQuestions;

    document.getElementById("feedback").innerText = "";

    document.getElementById("nextBtn").classList.add("hidden");

    const item = questions[current];

    // แสดงโจทย์ตามโหมด
    if(mode === "symbol") {

        document.getElementById("question").innerText =
            item.symbol;

    } else {

        document.getElementById("question").innerText =
            item.mass;

    }

    // สร้างตัวเลือกคำตอบ
    const options = shuffle([
        item,
        ...shuffle(elements.filter(e => e !== item)).slice(0, 3)
    ]);

    const answers = document.getElementById("answers");

    answers.innerHTML = "";

    options.forEach(option => {

        const button = document.createElement("button");

        button.className = "answer-btn";

        // โหมดตัวย่อ: เลือกชื่อธาตุ
        // โหมดเลขมวล: เลือกชื่อธาตุ
        button.innerText = option.name;

        button.onclick = () => checkAnswer(button, option);

        answers.appendChild(button);

    });

}


// ตรวจสอบคำตอบ
function checkAnswer(button, selected) {

    if(answered) return;

    answered = true;

    const item = questions[current];

    const buttons = document.querySelectorAll(".answer-btn");

    buttons.forEach(btn => btn.disabled = true);

    if(selected === item) {

        score += pointsPerQuestion;
        correct++;

        button.classList.add("correct");

        document.getElementById("feedback").innerText =
            "✅ ถูกต้อง! +10 คะแนน";

    } else {

        wrong++;

        button.classList.add("wrong");

        document.getElementById("feedback").innerText =
            "❌ ไม่ถูกต้อง! คำตอบคือ " + item.name;

        // แสดงคำตอบที่ถูกต้อง
        buttons.forEach(btn => {

            if(btn.innerText === item.name) {
                btn.classList.add("correct");
            }

        });

    }

    document.getElementById("score").innerText = score;

    document.getElementById("nextBtn").classList.remove("hidden");

    if(current === totalQuestions - 1) {

        document.getElementById("nextBtn").innerText =
            "ดูผลคะแนน 🏆";

    } else {

        document.getElementById("nextBtn").innerText =
            "ข้อต่อไป ➜";

    }

}


// ไปข้อถัดไป
function nextQuestion() {

    current++;

    if(current < totalQuestions) {

        showQuestion();

    } else {

        endGame();

    }

}


// จบเกมและสรุปคะแนน
function endGame() {

    clearInterval(timerInterval);

    elapsed = Math.floor((Date.now() - startTime) / 1000);

    showScreen("resultScreen");

    document.getElementById("finalScore").innerText =
        score;

    document.getElementById("correctCount").innerText =
        correct;

    document.getElementById("wrongCount").innerText =
        wrong;

    document.getElementById("finalTime").innerText =
        formatTime(elapsed);

}


// เล่นอีกครั้งในโหมดเดิม
function replayGame() {

    startGame(mode);

}


// กลับหน้าเลือกโหมด
function showMenu() {

    clearInterval(timerInterval);

    showScreen("menuScreen");

}

</script>

</body>
</html>
