from flask import Flask, render_template, send_from_directory, request
import os
import subprocess
import datetime
import platform

app = Flask(__name__, static_folder='.')

def is_windows():
    return platform.system().lower().startswith("win")

@app.route('/')
def index():
    return send_from_directory('.', 'hindi_os_web.html')

@app.route('/run/<command>', methods=['GET'])
def run(command):
    try:
        if command == "list":
            return subprocess.getoutput("dir" if is_windows() else "ls")

        elif command == "create":
            filename = "नयी_फाइल.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("यह एक नई फाइल है।")
            return f"✅ '{filename}' बनाई गई।"

        elif command == "delete":
            filename = "नयी_फाइल.txt"
            if os.path.exists(filename):
                os.remove(filename)
                return f"🗑️ '{filename}' मिटा दी गई।"
            else:
                return "⚠️ फ़ाइल नहीं मिली।"

        elif command == "calendar":
            import calendar
            now = datetime.datetime.now()
            return calendar.month(now.year, now.month)

        elif command == "clock":
            return datetime.datetime.now().strftime("⌚ %H:%M:%S\n📅 %d-%m-%Y")

        elif command == "calculator":
            return '''<form onsubmit="submitCalc(event)">🧮 कैलकुलेशन करें: <input name="exp" id="calc-input" placeholder="8*5+2"/><button>गणना</button></form>
            <script>
              async function submitCalc(e) {
                e.preventDefault();
                const exp = document.getElementById('calc-input').value;
                const res = await fetch('/calc', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'}, body: 'exp='+encodeURIComponent(exp)});
                const data = await res.text();
                document.getElementById('output').textContent = data;
              }
            </script>'''

        elif command == "text":
            return '''<form onsubmit="saveText(event)"><textarea id="txt-content" rows="10" cols="50">यहाँ कुछ लिखें...</textarea><br><button>सहेजें</button></form>
            <script>
              async function saveText(e) {
                e.preventDefault();
                const text = document.getElementById('txt-content').value;
                await fetch('/textsave', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'}, body: 'text='+encodeURIComponent(text)});
                document.getElementById('output').textContent = '✅ टेक्स्ट सहेजा गया';
              }
            </script>'''

        elif command == "media":
            return '''🎵 <audio controls><source src="sample.mp3" type="audio/mpeg">ब्राउज़र मीडिया सपोर्ट नहीं करता।</audio>'''

        elif command == "camera":
            return '''📸 <video id="cam" width="320" height="240" autoplay></video>
            <script>
              navigator.mediaDevices.getUserMedia({ video: true })
              .then(stream => { document.getElementById('cam').srcObject = stream; });
            </script>'''

        elif command == "file":
            return subprocess.getoutput("dir /Q" if is_windows() else "ls -al")

        elif command == "process":
            return subprocess.getoutput("tasklist" if is_windows() else "ps aux --sort=-%mem | head -n 10")

        elif command == "memory":
            if is_windows():
                return subprocess.getoutput("systeminfo | findstr /C:\"Available Physical Memory\"")
            else:
                return subprocess.getoutput("free -h")

        elif command == "exit":
            return "🚪 धन्यवाद! बाहर निकलें।"

        else:
            return "⚠️ अमान्य आदेश।"

    except Exception as e:
        return f"❌ त्रुटि: {str(e)}"

@app.route('/calc', methods=['POST'])
def calc():
    try:
        exp = request.form.get('exp')
        result = str(eval(exp))
        return f"📊 परिणाम: {result}"
    except:
        return "⚠️ अमान्य गणना।"

@app.route('/textsave', methods=['POST'])
def save_text():
    text = request.form.get('text')
    with open("user_text.txt", "w", encoding="utf-8") as f:
        f.write(text)
    return "ok"

if __name__ == '__main__':
    app.run(debug=True)
