class Alphabet:
    def __init__(self, lang: str, letters: list[str]):
        self.lang = lang 
        self.letters = letters 
    def print(self):
        print (" ".join(self.letters))
    def letters_num(self):
        return len(self.letters)
ua = Alphabet("uk", ["а", "б", "в"])
ua.print()
print(ua.letters_num())

class EngAlphabet(Alphabet):
    _letters_num = 26

    def __init__(self):
        super().__init__("En", list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))

    def s_en_letter(self, letter: str):
        return letter.upper() in self.letters

    def letters_num(self):
        return self._letters_num

    @staticmethod
    def example():
        return "Hello, world! This is a short English example."


en = EngAlphabet()
en.print()
print(en.letters_num())
print(en.s_en_letter("F"))
print(en.s_en_letter("Щ"))
print(EngAlphabet.example())
