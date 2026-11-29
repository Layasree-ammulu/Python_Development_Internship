try:
    # Input file name
    filename = input("Enter the text file name (with .txt): ")

    # Open and read file
    with open(filename, "r") as file:
        lines = file.readlines()

    # Initialize counters
    line_count = len(lines)
    word_count = 0
    char_count = 0
    word_frequency = {}

    # Process each line
    for line in lines:
        char_count += len(line)
        words = line.split()
        word_count += len(words)

        for word in words:
            word = word.lower().strip(".,!?;:\"()[]{}")
            word_frequency[word] = word_frequency.get(word, 0) + 1

    # Display results
    print("\n📊 Text File Analysis Report")
    print("-" * 35)
    print(f"Total Lines      : {line_count}")
    print(f"Total Words      : {word_count}")
    print(f"Total Characters : {char_count}")

    print("\n🔁 Word Frequency (Top 10):")
    print("-" * 35)

    sorted_words = sorted(word_frequency.items(), key=lambda x: x[1], reverse=True)

    for word, count in sorted_words[:10]:
        print(f"{word:<15} : {count}")

except FileNotFoundError:
    print("❌ Error: File not found.")

except Exception as e:
    print("❌ An unexpected error occurred:", e)
