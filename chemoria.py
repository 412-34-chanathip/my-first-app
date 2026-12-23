
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chemistry Match Game</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Arial,sans-serif;background:linear-gradient(135deg,#d9f0ff,#eadfff);color:#17366b;text-align:center}
.container{max-width:900px;margin:24px auto;padding:14px}
.screen{display:none;background:white;padding:26px;border-radius:24px;box-shadow:0 5px 20px #809acb55}
.screen.active{display:block}
h1{color:#1260bd}
button{border:0;border-radius:15px;padding:14px 22px;margin:9px;font-size:18px;font-weight:bold;cursor:pointer}
.mode-btn{width:80%;max-width:400px;background:#bce5ff;color:#164c91;border:3px solid #459ce8}
.mass-btn{background:#e4caff;border-color:#a46bd9}
.info{display:flex;justify-content:space-around;flex-wrap:wrap;background:#e8f4ff;border-radius:15px;padding:14px;margin-bottom:18px;font-weight:bold}
.question-card{background:#d6edff;border:4px solid #3b91df;border-radius:20px;padding:25px;margin:18px auto;max-width:380px}
.question{font-size:54px;font-weight:bold}
.answers{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;max-width:600px;margin:auto}
.answer-btn{background:#f0e6ff;border:3px solid #a77be0;color:#293e72;min-height:76px}
.answer-btn:disabled{cursor:default}
.correct{background:#8ce58b!important}
.wrong{background:#ffaaaa!important}
#feedback{font-size:21px;font-weight:bold;margin:18px;min-height:28px}
.next-btn{background:#3187ed;color:white}
.result-box{background:#e6f6ff;border-radius:18px;padding:20px;margin:18px;font-size:21px;line-height:2}
.restart-btn{background:#68d64c;color:white}
.menu-btn{background:#a67ae5;color:white}
@media(max-width:520px){.screen{padding:16px}h1{font-size:27px}.question{font-size:44px}}
</style>
</head>
<body>
<div class="container">

<section id="menuScreen" class="screen active">
<h1>⚛️ Chemistry Match</h1>
<h2>เกมจับคู่ธาตุเคมี</h2>
<p>เลือกหมวดเกมที่ต้องการเล่น</p>
<button class="mode-btn" onclick="startGame('symbol')">⚛️ จับคู่ตัวย่อธาตุ</button><br>
<button class="mode-btn mass-btn" onclick="startGame('mass')">🧪 จับคู่เลขมวล</button>
</section>

<section id="gameScreen" class="screen">
<h1>⚛️ Chemistry Match</h1>
<div class="info">
<span>⏱ เวลา: <span id="timer">00:00</span></span>
<span>⭐ คะแนน: <span id="score">0</span></span>
<span>ข้อ: <span id="progress">1/10</span></span>
</div>
<h2 id="modeTitle"></h2>
<p id="instruction">เลือกคำตอบที่ตรงกับโจทย์</p>
<div class="question-card"><div id="question" class="question"></div></div>
<div id="answers" class="answers"></div>
<div id="feedback"></div>
<button id="nextBtn" class="next-btn" style="display:none" onclick="nextQuestion()">ข้อต่อไป</button>
</section>

<section id="resultScreen" class="screen">
<h1>🏆 จบเกมแล้ว!</h1>
<h2>สรุปผลการเล่น</h2>
<div class="result-box">
⭐ คะแนนรวม: <strong id="finalScore">0</strong> คะแนน<br>
✅ ตอบถูก: <strong id="correctCount">0</strong> / 10 ข้อ<br>
❌ ตอบผิด: <strong id="wrongCount">0</strong> ข้อ<br>
⏱ เวลาที่ใช้: <strong id="finalTime">00:00</strong>
</div>
<button class="restart-btn" onclick="replayGame()">🔄 เล่นอีกครั้ง</button>
<button class="menu-btn" onclick="showMenu()">🏠 กลับไปเลือกโหมด</button>
</section>

</div>
<script>
const elements=[
["H","Hydrogen",1],["He","Helium",4],
["Li","Lithium",7],["Be","Beryllium",9],
["B","Boron",11],["C","Carbon",12],
["N","Nitrogen",14],["O","Oxygen",16],
["F","Fluorine",19],["Ne","Neon",20],
["Na","Sodium",23],["Mg","Magnesium",24],
["Al","Aluminium",27],["Si","Silicon",28],
["P","Phosphorus",31],["S","Sulfur",32],
["Cl","Chlorine",35],["Ar","Argon",40],
["K","Potassium",39],["Ca","Calcium",40]
].map(([symbol,name,mass])=>({symbol,name,mass}));

const totalQuestions=10,pointsPerQuestion=10;
let mode="",questions=[],current=0,score=0,correct=0,wrong=0,startTime=0,timerInterval=null,answered=false;

function showScreen(id){
 document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
 document.getElementById(id).classList.add("active");
}
function shuffle(array){
 let a=[...array];
 for(let i=a.length-1;i>0;i--){
  let j=Math.floor(Math.random()*(i+1));
  [a[i],a[j]]=[a[j],a[i]];
 }
 return a;
}
function formatTime(s){
 return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
}
function startGame(selectedMode){
 mode=selectedMode;score=0;correct=0;wrong=0;current=0;
 questions=shuffle(elements).slice(0,totalQuestions);
 document.getElementById("modeTitle").textContent=mode==="symbol"?"จับคู่ตัวย่อธาตุ":"จับคู่เลขมวล";
 document.getElementById("instruction").textContent=mode==="symbol"?"เลือกชื่อธาตุที่ตรงกับตัวย่อ":"เลือกชื่อธาตุที่ตรงกับเลขมวล";
 document.getElementById("score").textContent=0;
 showScreen("gameScreen");startTimer();showQuestion();
}
function startTimer(){
 clearInterval(timerInterval);startTime=Date.now();
 timerInterval=setInterval(()=>{
  document.getElementById("timer").textContent=formatTime(Math.floor((Date.now()-startTime)/1000));
 },1000);
}
function showQuestion(){
 answered=false;
 document.getElementById("progress").textContent=(current+1)+"/10";
 document.getElementById("feedback").textContent="";
 document.getElementById("nextBtn").style.display="none";
 document.getElementById("nextBtn").textContent=current===9?"ดูผลคะแนน 🏆":"ข้อต่อไป ➜";
 const item=questions[current];
 document.getElementById("question").textContent=mode==="symbol"?item.symbol:item.mass;
 const options=shuffle([item,...shuffle(elements.filter(e=>e!==item)).slice(0,3)]);
 const area=document.getElementById("answers");area.innerHTML="";
 options.forEach(option=>{
  const btn=document.createElement("button");
  btn.className="answer-btn";btn.textContent=option.name;
  btn.onclick=()=>checkAnswer(btn,option);
  area.appendChild(btn);
 });
}
function checkAnswer(button,selected){
 if(answered)return;
 answered=true;
 const item=questions[current];
 document.querySelectorAll(".answer-btn").forEach(b=>b.disabled=true);
 if(selected===item){
  score+=pointsPerQuestion;correct++;
  button.classList.add("correct");
  document.getElementById("feedback").textContent="✅ ถูกต้อง! +10 คะแนน";
 }else{
  wrong++;button.classList.add("wrong");
  document.querySelectorAll(".answer-btn").forEach(b=>{
   if(b.textContent===item.name)b.classList.add("correct");
  });
  document.getElementById("feedback").textContent="❌ คำตอบคือ "+item.name;
 }
 document.getElementById("score").textContent=score;
 document.getElementById("nextBtn").style.display="inline-block";
}
function nextQuestion(){
 current++;
 if(current<totalQuestions)showQuestion();
 else endGame();
}
function endGame(){
 clearInterval(timerInterval);
 document.getElementById("finalScore").textContent=score;
 document.getElementById("correctCount").textContent=correct;
 document.getElementById("wrongCount").textContent=wrong;
 document.getElementById("finalTime").textContent=formatTime(Math.floor((Date.now()-startTime)/1000));
 showScreen("resultScreen");
}
function replayGame(){startGame(mode);}
function showMenu(){clearInterval(timerInterval);showScreen("menuScreen");}
</script>
</body>
</html>
