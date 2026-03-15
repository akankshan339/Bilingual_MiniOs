from flask import Flask, render_template, request
import subprocess
import os
import platform
import datetime
import calendar

app = Flask(__name__)


def is_windows():
    return platform.system().lower().startswith("win")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run_command():
    cmd = request.form.get("command", "").strip()  # Corrected indentation here
    if not cmd: 
        return "⚠️ कोई आदेश नहीं मिला।"

    try:
        if cmd == "सूची":
            return subprocess.getoutput("dir" if is_windows() else "ls")

        elif cmd == "बनाओ":
            filename = "नयी_फाइल.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("यह एक नई फाइल है।")
            return f"✅ '{filename}' बनाई गई।"

        elif cmd == "मिटाओ":
            filename = "नयी_फाइल.txt"
            if os.path.exists(filename):
                os.remove(filename)
                return f"🗑️ '{filename}' मिटा दी गई।"
            else:
                return "⚠️ फ़ाइल नहीं मिली।"

        elif cmd == "कैलेंडर":
            now = datetime.datetime.now()
            return calendar.month(now.year, now.month)

        elif cmd == "घड़ी":
            now = datetime.datetime.now()
            return now.strftime("⌚ समय: %H:%M:%S\n📅 दिनांक: %d-%m-%Y")

        elif cmd == "कैलकुलेटर":
            return "🧮 कैलकुलेटर उपयोग के लिए JavaScript इनपुट जल्द जोड़ा जाएगा।"

        elif cmd == "टेक्स्ट":
            return "✍️ टेक्स्ट एडिटर वेब इंटरफेस पर नहीं खोला जा सकता।"

        elif cmd == "मीडिया":
            return "🎵 मीडिया प्लेयर ब्राउज़र में चलाना संभव नहीं।"

        elif cmd == "कैमरा":
            return "📸 कैमरा एक्सेस वेब ब्राउज़र से सीमित है।"

        elif cmd == "फ़ाइल":
            return subprocess.getoutput("dir /Q" if is_windows() else "ls -al")

        elif cmd == "प्रोसेस":
            return subprocess.getoutput("tasklist" if is_windows() else "ps aux --sort=-%mem | head -n 10")

        elif cmd == "मेमोरी":
            if is_windows():
                return subprocess.getoutput("systeminfo | findstr /C:\"Available Physical Memory\"")
            else:
                return subprocess.getoutput("free -h")

        elif cmd == "बाहर":
            return "🚪 धन्यवाद! बाहर निकलें।"

        else:
            return "⚠️ अमान्य आदेश।"

    except Exception as e:
        return f"❌ त्रुटि: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)
