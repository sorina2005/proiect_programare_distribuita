# morse_logic.py
import winsound

class MorseTranslator:
    def __init__(self):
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
        self._reverse_dict = {value: key for key, value in self._morse_code_dict.items()}

    def text_to_morse(self, text: str) -> str:
        if not text: raise ValueError("Empty Input")
        text = text.upper()
        morse = [self._morse_code_dict.get(char, '?' if char != ' ' else '/') for char in text]
        return ' '.join(morse)

    def morse_to_text(self, morse: str) -> str:
        if not morse: raise ValueError("Empty Input")
        words = morse.strip().split('/')
        decoded = []
        for word in words:
            chars = [self._reverse_dict.get(c, '#') for c in word.strip().split(' ') if c]
            decoded.append("".join(chars))
        return " ".join(decoded)

    def play_tone(self, frequency, duration_ms):
        winsound.Beep(frequency, duration_ms)