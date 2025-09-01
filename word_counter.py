def word_counter():
    print("📄 Word Counter Program")
    print("Enter your text (type 'END' in a new line to finish):")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == 'END':
            break
        lines.append(line)

    full_text = "\n".join(lines)
    
    word_count = len(full_text.split())
    char_count = len(full_text)
    line_count = len(lines)

    print("\n📊 Result:")
    print(f"Total Characters: {char_count}")
    print(f"Total Words: {word_count}")
    print(f"Total Lines: {line_count}")

# Run the function
word_counter()
