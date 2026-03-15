#!/bin/bash
export LANG="en_IN.UTF-8"
export LC_ALL="en_IN.UTF-8"

command="$1"
arg1="$2"
arg2="$3"
arg3="$4"

case "$command" in
"suchi"|"सूची")
echo "📂 डायरेक्टरी की सामग्री:"
ls
;;

"banaao"|"बनाओ")
filename="${arg1:-नयी_फाइल.txt}"
content="${arg2:-यह एक नई फ़ाइल है।}"
echo "$content" > "$filename"
echo "✅ '$filename' नाम की फ़ाइल बना दी गई है।"
;;

"mitao"|"मिटाओ")
filename="${arg1:-नयी_फाइल.txt}"
if [ -f "$filename" ]; then
rm "$filename"
echo "✅ '$filename' मिटा दी गई है।"
else
echo "⚠️ '$filename' फ़ाइल नहीं मिली।"
fi
;;

"calendar"|"कैलेंडर")
year=${arg1:-$(date +%Y)}
month=${arg2:-$(date +%m)}
cal "$month" "$year"
;;

"ghadi"|"घड़ी")
echo "⌚ समय: $(date +"%H:%M:%S")"
echo "📅 दिनांक: $(date +"%d-%m-%Y")"
;;

"calculator"|"कैलकुलेटर")
expr=$(echo "$arg1" | sed 's/[^0-9+*/().-]//g')
if [ -z "$expr" ]; then
echo "⚠️ अमान्य गणना।"
else
result=$(awk "BEGIN { print $expr }")
echo "📊 परिणाम: $result"
fi
;;

"text"|"टेक्स्ट"|"notepad"|"editor")
file="${arg1:-note.txt}"
if command -v notepad.exe > /dev/null; then
notepad "$file"
elif command -v nano > /dev/null; then
nano "$file"
else
vi "$file"
fi
echo "✅ '$file' संपादित किया गया।"
;;

"media"|"मीडिया")
file="$arg1"
if [ -f "$file" ]; then
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
start "" "$file"
else
xdg-open "$file"
fi
echo "▶️ '$file' चलाया जा रहा है।"
else
echo "⚠️ '$file' फ़ाइल नहीं मिली।"
fi
;;

"camera"|"कैमरा")
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
powershell.exe start microsoft.windows.camera:
echo "📸 कैमरा ऐप चालू की गई।"
else
echo "⚠️ यह सुविधा केवल Windows में समर्थित है।"
fi
;;

"file"|"फ़ाइल")
sub="$arg1"
case "$sub" in
"list"|"ls"|"1")
ls -al
;;
"mkdir"|"2")
folder="${arg2:-नई_डायरेक्टरी}"
mkdir "$folder"
echo "✅ '$folder' फोल्डर बना।"
;;
"rmdir"|"3")
rmdir "$arg2" 2>/dev/null || echo "⚠️ '$arg2' खाली नहीं है या मौजूद नहीं।"
;;
"copy"|"cp"|"4")
cp "$arg2" "$arg3"
echo "✅ '$arg2' से '$arg3' में कॉपी किया।"
;;
"move"|"mv"|"5")
mv "$arg2" "$arg3"
echo "✅ '$arg2' को '$arg3' में स्थानांतरित किया।"
;;
*)
echo "⚠️ अमान्य फ़ाइल विकल्प!"
;;
esac
;;

"process"|"प्रोसेस")
sub="$arg1"
case "$sub" in
"1")
ps aux
;;
"2")
pname="$arg2"
ps aux | grep "$pname" | grep -v grep
;;
"3")
pid="$arg2"
kill "$pid" && echo "✅ PID $pid समाप्त किया।" || echo "⚠️ PID $pid को समाप्त नहीं किया जा सका।"
;;
"4")
ps aux --sort=-%mem | head -n 6
;;
*)
echo "⚠️ अमान्य प्रोसेस विकल्प!"
;;
esac
;;

"memory"|"मेमोरी")
sub="$arg1"
case "$sub" in
"1")
echo "📊 RAM जानकारी:"
if command -v free > /dev/null; then
free -h
else
wmic memorychip get capacity
systeminfo | findstr /C:"Available Physical Memory"
fi
;;
"2")
echo "📈 RAM टॉप प्रोसेस:"
tasklist /FI "STATUS eq running" /FO TABLE | head -n 7 2>/dev/null || ps aux --sort=-%mem | head -n 6
;;
*)
echo "⚠️ अमान्य मेमोरी विकल्प!"
;;
esac
;;

"exit"|"बाहर")
echo "👋 प्रणाली से बाहर निकल रहे हैं। धन्यवाद!"
;;

*)
echo "⚠️ अमान्य आदेश '$command'। उपलब्ध आदेश: suchi, banaao, mitao, calendar, ghadi, calculator, text, media, camera, file, process, memory, exit"
;;
esac
