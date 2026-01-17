class TriangleChecker:
    def __init__(self, a, b, c):
        self.sides = (a, b, c)
    
    def is_triangle(self):
        a, b, c = self.sides

        if not all(isinstance(x, (int, float)) for x in (a, b, c)) or any(x <= 0 for x in (a, b, c)):
            return "Із від'ємними числами нічого не вийде!"
        
        if a + b > c and a + c > b and b + c > a:
            return "Ура, можна побудувати трикутник!"
        else:
            return "На жаль, з цього трикутник не зробити."
