from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    now = datetime.now().strftime("%d %b %Y, %I:%M:%S %p")
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DevOps CI/CD | Live</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    min-height:100vh;
    display:flex; justify-content:center; align-items:center;
    background: radial-gradient(circle at 20% 20%, #1e3a8a 0%, #0f172a 45%, #020617 100%);
    font-family:'Segoe UI', Tahoma, sans-serif;
    color:#e2e8f0; padding:20px;
  }}
  .card {{
    background: rgba(30,41,59,0.55);
    backdrop-filter: blur(18px);
    border:1px solid rgba(255,255,255,0.08);
    border-radius:24px;
    padding:48px 56px;
    text-align:center;
    max-width:640px; width:100%;
    box-shadow: 0 30px 60px rgba(0,0,0,0.55);
    animation: rise 0.8s ease;
  }}
  @keyframes rise {{ from{{opacity:0; transform:translateY(25px);}} to{{opacity:1; transform:translateY(0);}} }}
  .live {{
    display:inline-flex; align-items:center; gap:8px;
    background: rgba(16,185,129,0.12);
    color:#10b981; padding:7px 16px; border-radius:30px;
    font-size:0.8rem; font-weight:600;
    border:1px solid rgba(16,185,129,0.35);
    margin-bottom:22px;
  }}
  .dot {{
    width:8px; height:8px; border-radius:50%; background:#10b981;
    animation: pulse 1.6s infinite;
  }}
  @keyframes pulse {{
    0%{{box-shadow:0 0 0 0 rgba(16,185,129,0.6);}}
    70%{{box-shadow:0 0 0 10px rgba(16,185,129,0);}}
    100%{{box-shadow:0 0 0 0 rgba(16,185,129,0);}}
  }}
  h1 {{
    font-size:2.6rem; font-weight:800; margin-bottom:10px;
    background: linear-gradient(90deg,#38bdf8,#a78bfa,#f472b6);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
  }}
  p {{ color:#94a3b8; line-height:1.7; margin-bottom:28px; font-size:1.05rem; }}
  .stack {{ display:flex; gap:10px; justify-content:center; flex-wrap:wrap; margin-bottom:28px; }}
  .chip {{
    background: rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.1);
    padding:9px 16px; border-radius:10px;
    font-size:0.85rem; font-weight:600;
    transition: all 0.25s;
  }}
  .chip:hover {{ transform:translateY(-4px); border-color:#38bdf8; background:rgba(56,189,248,0.12); }}
  .clock {{
    font-family: 'Consolas', monospace;
    font-size:0.9rem; color:#64748b;
    border-top:1px solid rgba(255,255,255,0.07);
    padding-top:18px; margin-top:6px;
  }}
  .clock span {{ color:#38bdf8; }}
</style>
</head>
<body>
  <div class="card">
    <div class="live"><span class="dot"></span> Live &amp; Running</div>
    <h1>Hello DevOps! 🚀</h1>
    <p>This app is built, scanned, and deployed through an automated CI/CD pipeline.</p>
    <div class="stack">
      <span class="chip">Docker</span>
      <span class="chip">Jenkins</span>
      <span class="chip">Trivy</span>
      <span class="chip">AWS ECR</span>
      <span class="chip">Kubernetes</span>
    </div>
    <div class="clock">Server time: <span>{now}</span></div>
  </div>
</body>
</html>
"""

@app.route('/health')
def health():
    return {{"status": "healthy"}}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)