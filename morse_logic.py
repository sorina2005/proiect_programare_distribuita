
class MorseTranslator:
    """
    Handles the logic for translating text to Morse code and vice versa.
    """

    def __init__(self):
        # Define the dictionary as a private property
        self._morse_code_dict = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
            'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
            'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
            'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
            'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
            '4': '....-', '5': '.....', '6': '-....', '7': '--...',
            '8': '---..', '9': '----.', '0': '-----', ',': '--..--',
            '.': '.-.-.-', '?': '..--..', '/': '-..-.', '-': '-....-',
            '(': '-.--.', ')': '-.--.-'
        }
        # Create reverse dictionary dynamically for decoding
        self._reverse_dict = {value: key for key, value in self._morse_code_dict.items()}

    def text_to_morse(self, text: str) -> str:
        """Translates a string of text to Morse code."""
        if not text:
            raise ValueError("Input cannot be empty.")

        text = text.upper()
        morse_output = []

        for char in text:
            if char in self._morse_code_dict:
                morse_output.append(self._morse_code_dict[char])
            elif char == ' ':
                morse_output.append('/')
            else:
                # Handle unknown characters gracefully
                morse_output.append('?')

        return ' '.join(morse_output)

    def morse_to_text(self, morse_code: str) -> str:
        """Translates a string of Morse code to English text."""
        if not morse_code:
            raise ValueError("Input cannot be empty.")

        words = morse_code.strip().split('/')
        decoded_message = []

        for word in words:
            decoded_word = []
            chars = word.strip().split(' ')
            for char in chars:
                if char in self._reverse_dict:
                    decoded_word.append(self._reverse_dict[char])
                elif char == '':
                    continue
                else:
                    decoded_word.append('#')  # Marker for unknown morse sequence

            decoded_message.append("".join(decoded_word))

        return " ".join(decoded_message)