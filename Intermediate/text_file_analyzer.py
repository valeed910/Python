# Text File Analyzer

# Ask user for file name
file_name = input("Enter text file name: ")

# Starts a block to handle possible errors.
try:
    # Open the file
    with open(file_name, "r") as file:
        text = file.read()

    # Count lines
    lines = text.split('\n')   # Splits the text wherever a new line occurs.
    line_count = len(lines)

    # Count words
    words = text.split()  # Splits the text into individual words.
    word_count = len(words)

    # Count characters
    char_count = len(text)

    # Count vowels
    vowels = "aeiouAEIOU"
    vowel_count = 0
    for char in text:
        if char in vowels:
            vowel_count += 1

    # Count uppercase letters
    upper_count = 0
    for char in text:
        if char.isupper():
            upper_count += 1

    # Count lowercase letters
    lower_count = 0
    for char in text:
        if char.islower():
            lower_count += 1

    # Display results
    print("\n------ Text File Analysis ------")
    print("Lines      :", line_count)
    print("Words      :", word_count)
    print("Characters :", char_count)
    print("Vowels     :", vowel_count)
    print("Uppercase  :", upper_count)
    print("Lowercase  :", lower_count)

except FileNotFoundError:  # Executes if the specified file does not exist.
    print("Error: File not found.")