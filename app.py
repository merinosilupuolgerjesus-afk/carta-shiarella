from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Carta Para Shiarella 💌</title>

<style>
body{
margin:0;
padding:0;
background:linear-gradient(135deg,#fbc2eb,#a6c1ee);
font-family:'Georgia',serif;
overflow:hidden;
text-align:center;
}

.envelope{
position:absolute;
top:50%;
left:50%;
transform:translate(-50%,-50%);
width:90%;
max-width:320px;
height:200px;
background:#ff8fab;
border-radius:12px;
cursor:pointer;
transition:0.6s;
}

.envelope:before{
content:"";
position:absolute;
top:-100px;
left:0;
width:0;
height:0;
border-left:160px solid transparent;
border-right:160px solid transparent;
border-bottom:100px solid #ff5d8f;
}

.letter{
position:absolute;
top:50%;
left:50%;
transform:translate(-50%,-50%) scale(0);
width:90%;
max-width:600px;
background:#fffdf7;
padding:25px;
border-radius:12px;
box-shadow:0 15px 40px rgba(0,0,0,0.2);
transition:0.8s;
max-height:85vh;
overflow-y:auto;
}

.buttons{
margin-top:25px;
position:relative;
}

button{
padding:10px 20px;
font-size:16px;
border:none;
border-radius:10px;
cursor:pointer;
margin:10px;
}

#yes{
background:#ff4d6d;
color:white;
}

#no{
background:#555;
color:white;
position:absolute;
}

.heart{
position:absolute;
font-size:22px;
animation:explode 2s ease-out forwards;
}

@keyframes explode{
0%{opacity:1;transform:translate(0,0) scale(1);}
100%{opacity:0;transform:translate(var(--x),var(--y)) scale(2);}
}

.final-message{
position:absolute;
top:50%;
left:50%;
transform:translate(-50%,-50%);
font-size:22px;
padding:20px;
animation:fadeIn 2s ease-in-out;
}

@keyframes fadeIn{
from{opacity:0;}
to{opacity:1;}
}

@media(max-width:480px){
.letter{font-size:14px;}
}
</style>
</head>

<body>

<div class="envelope" onclick="openLetter()"></div>

<div class="letter" id="letter">
<h2>Para Ti 💖</h2>

<p>
Ya va mucho tiempo desde que no hablamos frente a frente.
Si pudieras darme la oportunidad de volver a como todo era antes,
sé que he cometido algunos errores estúpidos, como aislarme de ti
o tratar de alejarme por pensar que ya no tenía espacio en tu mundo.
Discúlpame si esto te genera dudas; conversemoslo con calma.
Sé que no soy la mejor persona para ti en este mundo,
pero en mi corazón tú sí lo eres.
Si de alguna u otra forma crees que esto es tonto de mi parte,
házmelo saber; nunca te reprimas ante mí.
Te quiere mucho, un hombre enamorado.
</p>

<h3>¿Me darías la oportunidad de volver a intentarlo? 💌</h3>

<div class="buttons">
<button id="yes" onclick="accept()">Sí 💞</button>
<button id="no" onmouseover="moveButton()">No 🙈</button>
</div>

</div>

<script>
function openLetter(){
document.querySelector(".envelope").style.display="none";
document.getElementById("letter").style.transform="translate(-50%,-50%) scale(1)";
}

function moveButton(){
var button=document.getElementById("no");
var x=Math.random()*(window.innerWidth-100);
var y=Math.random()*(window.innerHeight-100);
button.style.left=x+"px";
button.style.top=y+"px";
}

function accept(){
for(let i=0;i<120;i++){
let heart=document.createElement("div");
heart.className="heart";
heart.innerHTML="💖";
let x=(Math.random()-0.5)*1200+"px";
let y=(Math.random()-0.5)*900+"px";
heart.style.setProperty('--x',x);
heart.style.setProperty('--y',y);
heart.style.left="50%";
heart.style.top="50%";
document.body.appendChild(heart);
setTimeout(()=>{heart.remove();},2000);
}

setTimeout(()=>{
document.body.innerHTML="<div class='final-message'>💞 Gracias por darme otra oportunidad 💞</div>";
},2000);
}
</script>

</body>
</html>
"""

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
