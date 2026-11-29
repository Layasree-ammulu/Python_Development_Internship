try:
    # Input file name
    filename = input("Enter the file name (with .txt): ")

    # Open and read the file
    file = open(filename, "r")
    content = file.read()
    file.close()

    # Words for replacement
    find_word = input("Enter the word to find: ")
    replace_word = input("Enter the word to replace with: ")

    # Replace the word
    modified_content = content.replace(find_word, replace_word)

    # Write back to the file
    file = open(filename, "w")
    file.write(modified_content)
    file.close()

    print("✅ Word replacement completed successfully!")

except FileNotFoundError:
    print("❌ Error: File not found. Please check the file name.")

except PermissionError:
    print("❌ Error: Permission denied. Cannot access the file.")

except Exception as e:
    print("❌ An unexpected error occurred:", e)
