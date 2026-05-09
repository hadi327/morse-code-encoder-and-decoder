morse_dict = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....',
    '7': '--...', '8': '---..', '9': '----.',
    '0': '-----', ' ': '/'
}

reverse_dict = {value: key for key, value in morse_dict.items()}


def encode(text):
    text = text.upper()
    morse = ""

    for char in text:
        if char in morse_dict:
            morse += morse_dict[char] + " "

    return morse


def decode(morse):
    words = morse.split(" ")
    text = ""

    for code in words:
        if code in reverse_dict:
            text += reverse_dict[code]

    return text


while True:
    print("\n1. Encode")
    print("2. Decode")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        text = input("Enter text: ")
        print("Morse Code:", encode(text))

    elif choice == "2":
        morse = input("Enter Morse Code: ")
        print("Decoded Text:", decode(morse))

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")