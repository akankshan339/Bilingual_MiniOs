def banaao_command():
    filename = input("फ़ाइल का नाम दर्ज करें: ")
    content = input("फ़ाइल में लिखने के लिए सामग्री दर्ज करें: ")
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"'{filename}' नाम की फ़ाइल बना दी गई है।")
