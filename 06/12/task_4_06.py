from string import ascii_uppercase

class Alphabet:

    def __init__(self, language, letters):
        self.language = language
        self.letters = letters

    def print(self):
        print("".join(self.letters))

    def letters_num(self):
        return len(self.letters)
    
class EngAlphabet(Alphabet):

    __letters_num = 26 

    def __init__(self):
        super().__init__("En", list(ascii_uppercase))

    def is_en_letter(self, letter):
        return letter.upper() in self.letters

    def letters_num(self):
        return EngAlphabet.__letters_num

    @staticmethod
    def example():
        return "Hello, world! This is an example English sentence."
