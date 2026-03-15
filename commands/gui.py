import os
import subprocess
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox

# Helper Functions
def run_command(cmd):
    try:
        output = subprocess.getoutput(cmd)
        result_box.config(state="normal")
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, output)
        result_box.config(state="disabled")
    except Exception as e:
        result_box.config(state="normal")
        result_box.insert(tk.END, f"\n⚠️ Error: {str(e)}")
        result_box.config(state="disabled")

# Functional Commands
def list_files():
    run_command("dir" if os.name == 'nt' else "ls")

def create_file():
    filename = simpledialog.askstring("📄 नई फ़ाइल", "फ़ाइल का नाम:")
    if filename:
        content = simpledialog.askstring("📄 सामग्री", "फ़ाइल की सामग्री:")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content or "")
        run_command(f"type {filename}" if os.name == 'nt' else f"cat {filename}")

def delete_file():
    filename = simpledialog.askstring("🗑️ फ़ाइल हटाएँ", "फ़ाइल का नाम:")
    if filename and os.path.exists(filename):
        os.remove(filename)
        result_box.config(state="normal")
        result_box.insert(tk.END, f"\n✅ '{filename}' हटा दिया गया है।")
        result_box.config(state="disabled")
    else:
        result_box.config(state="normal")
        result_box.insert(tk.END, f"\n⚠️ फ़ाइल '{filename}' नहीं मिली।")
        result_box.config(state="disabled")

def show_calendar():
    month = simpledialog.askinteger("📅 महीना", "महीना दर्ज करें (1-12):")
    year = simpledialog.askinteger("📅 वर्ष", "वर्ष दर्ज करें:")
    if month and year:
        try:
            import calendar
            cal = calendar.month(year, month)
            result_box.config(state="normal")
            result_box.delete("1.0", tk.END)
            result_box.insert(tk.END, cal)
            result_box.config(state="disabled")
        except Exception as e:
            result_box.config(state="normal")
            result_box.insert(tk.END, f"\n⚠️ {e}")
            result_box.config(state="disabled")

def show_time():
    from datetime import datetime
    now = datetime.now()
    result_box.config(state="normal")
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, now.strftime("\n⌚ समय: %H:%M:%S\n📅 दिनांक: %d-%m-%Y"))
    result_box.config(state="disabled")

def calculator():
    expr = simpledialog.askstring("🧮 कैलकुलेटर", "गणना दर्ज करें (उदाहरण: 5+3):")
    if expr:
        try:
            result = eval(expr)
            result_box.config(state="normal")
            result_box.insert(tk.END, f"\n📊 परिणाम: {result}")
            result_box.config(state="disabled")
        except:
            result_box.config(state="normal")
            result_box.insert(tk.END, "\n⚠️ अमान्य गणना।")
            result_box.config(state="disabled")

def text_editor():
    filename = filedialog.askopenfilename()
    if filename:
        os.system(f"notepad {filename}" if os.name == 'nt' else f"xdg-open {filename}")

def media_player():
    filepath = filedialog.askopenfilename(filetypes=[("Media Files", "*.mp3 *.mp4 *.wav")])
    if filepath:
        os.startfile(filepath) if os.name == 'nt' else subprocess.Popen(['xdg-open', filepath])

def camera():
    try:
        os.system("start microsoft.windows.camera:") if os.name == 'nt' else result_box.insert(tk.END, "\n📸 कैमरा वेब आधारित है।")
    except:
        result_box.config(state="normal")
        result_box.insert(tk.END, "\n⚠️ कैमरा नहीं चल पाया।")
        result_box.config(state="disabled")

def file_management():
    run_command("dir /Q" if os.name == 'nt' else "ls -al")

def process_management():
    run_command("tasklist" if os.name == 'nt' else "ps aux --sort=-%mem | head -n 10")

def memory_management():
    if os.name == 'nt':
        run_command("systeminfo | findstr /C:\"Available Physical Memory\"")
    else:
        run_command("free -h")

def clear_output():
    result_box.config(state="normal")
    result_box.delete("1.0", tk.END)
    result_box.config(state="disabled")

# GUI Setup
root = tk.Tk()
root.title("🙏 हिंदी ऑपरेटिंग सिस्टम GUI")
root.geometry("1000x800")
root.configure(bg="#f0f0f0")

button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=10)

commands = [
    ("📂 सूची", list_files),
    ("📝 बनाओ", create_file),
    ("🗑️ मिटाओ", delete_file),
    ("📅 कैलेंडर", show_calendar),
    ("🕒 घड़ी", show_time),
    ("🧮 कैलकुलेटर", calculator),
    ("✍️ टेक्स्ट एडिटर", text_editor),
    ("🎵 मीडिया", media_player),
    ("📸 कैमरा", camera),
    ("🗃️ फ़ाइल प्रबंधन", file_management),
    ("🧠 प्रोसेस", process_management),
    ("💾 मेमोरी", memory_management),
    ("🧹 साफ करें", clear_output)
]

for text, func in commands:
    btn = tk.Button(button_frame, text=text, command=func, width=20, height=2,
                   font=("Arial", 10, "bold"), bg="#4CAF50", fg="white",
                   activebackground="#45a049", relief="raised", bd=3)
    btn.pack(pady=3)

result_frame = tk.Frame(root)
result_frame.pack(expand=True, fill="both", padx=10, pady=10)

scrollbar = tk.Scrollbar(result_frame)
scrollbar.pack(side="right", fill="y")

result_box = tk.Text(result_frame, wrap=tk.WORD, yscrollcommand=scrollbar.set,
                     font=("Courier New", 12), bg="white", fg="#333", bd=2, relief="sunken")
result_box.pack(expand=True, fill="both")
result_box.config(state="disabled")

scrollbar.config(command=result_box.yview)

root.mainloop()
