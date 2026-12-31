from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html><head><style>
    body{background:#000;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;height:100vh;margin:0;font-family:sans-serif}
    .clock{width:280px;height:280px;border:6px solid #00ffff;border-radius:50%;position:relative;background:#111;box-shadow:0 0 40px #00ffff}
    .num{position:absolute;font-size:26px;font-weight:bold;transform:translate(-50%,-50%)}
    .hand{position:absolute;left:50%;bottom:50%;transform-origin:bottom;border-radius:10px}
    #h{width:8px;height:65px;background:#fff;margin-left:-4px}
    #m{width:6px;height:100px;background:#00ffff;margin-left:-3px}
    #s{width:3px;height:120px;background:red;margin-left:-1.5px}
    .dot{width:16px;height:16px;background:#fff;border-radius:50%;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}
    h1{color:#00ffff}
    </style></head><body>
    <h1>YOUSIF CLOCK</h1>
    <div class="clock">
    <span class="num" style="top:12%;left:50%">12</span>
    <span class="num" style="top:50%;left:88%">3</span>
    <span class="num" style="top:88%;left:50%">6</span>
    <span class="num" style="top:50%;left:12%">9</span>
    <div id="h" class="hand"></div><div id="m" class="hand"></div><div id="s" class="hand"></div><div class="dot"></div>
    </div>
    <p>Made by Yousif - My First Server</p>
    <script>
    function tick(){
    let d=new Date(),s=d.getSeconds(),m=d.getMinutes(),h=d.getHours();
    document.getElementById('s').style.transform=`rotate(${s*6}deg)`;
    document.getElementById('m').style.transform=`rotate(${m*6+s*0.1}deg)`;
    document.getElementById('h').style.transform=`rotate(${(h%12)*30+m*0.5}deg)`;
    }
    setInterval(tick,1000); tick();
    </script></body></html>
    """


import os
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
