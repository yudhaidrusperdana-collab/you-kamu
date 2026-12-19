
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="For Nadya ❤️",
    page_icon="💗",
    layout="wide"
)

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
* {margin:0;padding:0;box-sizing:border-box;}

body {
    overflow:hidden;
    background:#050012;
    font-family:Arial,sans-serif;
    color:white;
}

.scene {
    height:750px;
    width:100%;
    position:relative;
    overflow:hidden;
    background:radial-gradient(ellipse at center,
    #43005d,#170025,#02000b);
    display:flex;
    justify-content:center;
    align-items:center;
    text-align:center;
    perspective:1000px;
}

.content {
    position:relative;
    z-index:10;
    width:100%;
    padding:15px;
}

.hidden {display:none!important;}

.name {
    font-size:clamp(30px,6vw,75px);
    font-weight:900;
    line-height:1.5;
    letter-spacing:5px;
    background:linear-gradient(
    90deg,#ff9ce9,#fff,#ff00a8,#d7a6ff,#fff);
    background-size:300%;
    -webkit-background-clip:text;
    color:transparent;
    animation:shine 3s linear infinite,
    flicker 1.5s infinite alternate,
    rotate3d 5s ease-in-out infinite;
}

@keyframes shine {to{background-position:300%;}}

@keyframes flicker {
    from {filter:drop-shadow(0 0 5px #ff00c8);opacity:.6;}
    to {filter:drop-shadow(0 0 35px #ff00c8);opacity:1;}
}

@keyframes rotate3d {
    0%,100% {transform:rotateY(-12deg) rotateX(5deg);}
    50% {transform:rotateY(12deg) rotateX(-5deg);}
}

.subtitle {
    margin-top:25px;
    color:#ffc5ee;
    letter-spacing:6px;
    font-size:16px;
    text-shadow:0 0 20px #ff00c8;
}

.word {
    font-size:clamp(45px,10vw,100px);
    font-weight:900;
    text-shadow:0 0 30px #ff00c8,0 0 70px #ff00c8;
    animation:zoom 1.3s ease;
}

@keyframes zoom {
    0% {transform:scale(0) rotateY(180deg);opacity:0;}
    100% {transform:scale(1) rotateY(0);opacity:1;}
}

.count {
    font-size:150px;
    font-weight:bold;
    color:#ff9ce9;
    text-shadow:0 0 50px #ff00c8;
    animation:zoom 1s ease;
}

.star {
    position:absolute;
    width:3px;height:3px;
    background:white;
    border-radius:50%;
    box-shadow:0 0 12px white;
    animation:twinkle 2s infinite alternate;
}

@keyframes twinkle {
    from {opacity:.1;transform:scale(.5);}
    to {opacity:1;transform:scale(2);}
}

.meteor {
    position:absolute;
    width:140px;height:2px;
    background:linear-gradient(90deg,transparent,white,#ff00dd);
    box-shadow:0 0 15px #ff00dd;
    animation:meteor 2s linear forwards;
}

@keyframes meteor {
    from {transform:translate(0,0) rotate(-35deg);opacity:1;}
    to {transform:translate(-500px,500px) rotate(-35deg);opacity:0;}
}

.floating {
    position:absolute;
    bottom:-50px;
    animation:floatUp linear forwards;
    pointer-events:none;
}

@keyframes floatUp {
    to {transform:translateY(-850px) rotate(360deg);opacity:0;}
}

/* GALAKSI */
.planet {
    position:absolute;
    width:100px;
    height:100px;
    border-radius:50%;
    top:12%;
    left:12%;
    background:radial-gradient(circle at 30% 30%,
    #fff,#c600ff,#290052);
    box-shadow:0 0 35px #d000ff;
    animation:planetFloat 8s ease-in-out infinite;
    opacity:.8;
}

.ring {
    position:absolute;
    width:160px;
    height:45px;
    border:3px solid #ff9ce9;
    border-radius:50%;
    transform:rotate(-25deg);
    top:40px;
    left:-30px;
    box-shadow:0 0 15px #ff00c8;
}

@keyframes planetFloat {
    0%,100% {transform:translateY(0) rotate(0);}
    50% {transform:translateY(35px) rotate(180deg);}
}

/* GELOMBANG CAHAYA */
.wave {
    position:absolute;
    width:300px;
    height:300px;
    border:2px solid #ff00bb;
    border-radius:50%;
    animation:wave 5s linear infinite;
    opacity:0;
}

@keyframes wave {
    0% {transform:scale(.2);opacity:.6;}
    100% {transform:scale(4);opacity:0;}
}

/* PENUTUP */
.love-heart {
    position:relative;
    width:330px;
    height:290px;
    transform:rotate(-45deg);
    animation:heartbeat 2s infinite;
    filter:drop-shadow(0 0 20px #ff00b7);
}

@keyframes heartbeat {
    0%,100% {transform:rotate(-45deg) scale(1);}
    50% {transform:rotate(-45deg) scale(1.12);}
}

.love-text {
    position:absolute;
    font-size:12px;
    font-weight:bold;
    color:white;
    text-shadow:0 0 10px #ff00c8,0 0 20px #ff00c8;
    white-space:nowrap;
    animation:loveGlow 1s infinite alternate;
}

@keyframes loveGlow {
    from {opacity:.35;}
    to {opacity:1;}
}

.final-title {
    font-size:24px;
    line-height:1.5;
    color:#ffb9e8;
    margin-top:30px;
    text-shadow:0 0 20px #ff00c8;
}

</style>
</head>

<body>

<div class="scene" id="scene">

    <div class="planet"><div class="ring"></div></div>

    <div class="content" id="opening">
        <div class="name">
            NADYA<br>
            APRILI BILQIS<br>
            HARAHAP
        </div>
        <div class="subtitle">
            ✨ A SPECIAL SURPRISE FOR YOU ✨
        </div>
    </div>

    <div class="content hidden" id="ready">
        <div class="word" id="readyWord"></div>
    </div>

    <div class="content hidden" id="countdown">
        <div class="count" id="count"></div>
    </div>

    <div class="content hidden" id="ending">
        <div class="love-heart" id="loveHeart"></div>
        <div class="final-title">
            NADYA APRILI BILQIS HARAHAP ❤️
            <br><br>
            I LOVE YOU FOREVER ✨
        </div>
    </div>

</div>

<script>

const scene=document.getElementById("scene");

// BINTANG
for(let i=0;i<180;i++){
    let s=document.createElement("div");
    s.className="star";
    s.style.left=Math.random()*100+"%";
    s.style.top=Math.random()*100+"%";
    s.style.animationDelay=Math.random()*3+"s";
    scene.appendChild(s);
}

// PARTIKEL TERBANG
function floating(){
    let f=document.createElement("div");
    f.className="floating";
    f.innerHTML=["❤️","💗","💕","🦋","✨","💖","🌹","💎","🌸"][
    Math.floor(Math.random()*9)];
    f.style.left=Math.random()*100+"%";
    f.style.fontSize=(15+Math.random()*30)+"px";
    f.style.animationDuration=(5+Math.random()*5)+"s";
    scene.appendChild(f);
    setTimeout(()=>f.remove(),10000);
}
setInterval(floating,220);

// METEOR
function meteor(){
    let m=document.createElement("div");
    m.className="meteor";
    m.style.left=(30+Math.random()*100)+"%";
    m.style.top=(Math.random()*35)+"%";
    scene.appendChild(m);
    setTimeout(()=>m.remove(),2200);
}
setInterval(meteor,700);

// GELOMBANG CAHAYA
function createWave(){
    let w=document.createElement("div");
    w.className="wave";
    w.style.left=Math.random()*100+"%";
    w.style.top=Math.random()*100+"%";
    scene.appendChild(w);
    setTimeout(()=>w.remove(),5000);
}
setInterval(createWave,1800);

// PERGANTIAN TULISAN
function startSurprise(){

    document.getElementById("opening").classList.add("hidden");
    document.getElementById("ready").classList.remove("hidden");

    let words=["ARE...","YOU...","READY? ❤️"];
    let i=0;

    function show(){
        if(i<words.length){
            let w=document.getElementById("readyWord");
            w.innerHTML=words[i];
            w.style.animation="none";
            void w.offsetWidth;
            w.style.animation="zoom 1.3s ease";
            i++;
            setTimeout(show,2200);
        }else{
            setTimeout(countdown,1000);
        }
    }
    show();
}

// COUNTDOWN
function countdown(){

    document.getElementById("ready").classList.add("hidden");
    document.getElementById("countdown").classList.remove("hidden");

    let numbers=["3","2","1","❤️"];
    let i=0;

    function next(){
        if(i<numbers.length){
            let c=document.getElementById("count");
            c.innerHTML=numbers[i];
            c.style.animation="none";
            void c.offsetWidth;
            c.style.animation="zoom 1s ease";
            i++;
            setTimeout(next,1800);
        }else{
            finish();
        }
    }
    next();
}

// LOVE HEART
function finish(){

    document.getElementById("countdown").classList.add("hidden");
    document.getElementById("ending").classList.remove("hidden");

    let heart=document.getElementById("loveHeart");

    for(let i=0;i<300;i++){

        let t=Math.random()*Math.PI*2;

        let x=16*Math.pow(Math.sin(t),3);
        let y=13*Math.cos(t)-5*Math.cos(2*t)
        -2*Math.cos(3*t)-Math.cos(4*t);

        let text=document.createElement("div");
        text.className="love-text";
        text.innerText="I LOVE YOU";

        text.style.left=(165+x*8-25)+"px";
        text.style.top=(125-y*8-5)+"px";
        text.style.animationDelay=Math.random()*2+"s";

        heart.appendChild(text);
    }
}

// OTOMATIS
setTimeout(startSurprise,10000);

</script>
</body>
</html>
""", height=750, scrolling=False)

