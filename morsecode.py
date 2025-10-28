# morse_converter.py
# Morse Code Encoder and Decoder (OOP Reusable Version)

class MorseCodeConverter:
    """Reusable Morse Code Converter with encode and decode functionality."""

    # Morse Code Dictionary
    MORSE_CODE_DICT = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
        'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
        'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
        'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
        'Y': '-.--', 'Z': '--..',

        '0': '-----', '1': '.----', '2': '..---', '3': '...--',
        '4': '....-', '5': '.....', '6': '-....', '7': '--...',
        '8': '---..', '9': '----.',

        ',': '--..--', '.': '.-.-.-', '?': '..--..', '/': '-..-.',
        '-': '-....-', '(': '-.--.', ')': '-.--.-', ' ': '/'
    }

    def __init__(self):
        """Initialize reverse dictionary for decoding."""
        self.morse_to_text = {v: k for k, v in self.MORSE_CODE_DICT.items()}

    def encode(self, text):
        """Convert text to Morse code."""
        encoded = []
        for char in text.upper():
            if char in self.MORSE_CODE_DICT:
                encoded.append(self.MORSE_CODE_DICT[char])
            else:
                encoded.append('?')  # unknown character
        return ' '.join(encoded)

    def decode(self, morse_code):
        """Convert Morse code to text."""
        decoded = []
        words = morse_code.split(' / ')
        for word in words:
            letters = word.split()
            decoded_word = ''.join(self.morse_to_text.get(letter, '?') for letter in letters)
            decoded.append(decoded_word)
        return ' '.join(decoded)

    def run(self):
        """Interactive command-line interface for Morse Code conversion."""
        print("🔠 Morse Code Converter 🔠")
        while True:
            print("\nChoose an option:")
            print("1. Encode Text → Morse Code")
            print("2. Decode Morse Code → Text")
            print("3. Exit")

            choice = input("Enter choice (1/2/3): ").strip()
            if choice == '1':
                text = input("Enter text to encode: ")
                print("Morse Code:", self.encode(text))
            elif choice == '2':
                morse = input("Enter Morse code to decode (use '/' for space): ")
                print("Decoded Text:", self.decode(morse))
            elif choice == '3':
                print("Goodbye 👋")
                break
            else:
                print("Invalid choice! Please enter 1, 2, or 3.")


# Keep same behavior when run directly
if __name__ == "__main__":
    converter = MorseCodeConverter()
    converter.run()
