class Weapon:
    def __init__(self, name, damage):
        """
        Konstruktor für eine Waffe.

        Parameter:
        - name: Name der Waffe (z.B. "Sword", "Axt")
        - damage: Schaden, den die Waffe beim Angriff verursacht

        Attribute:
        - self.name → Name der Waffe
        - self.damage → Stärke des Angriffs
        """
        self.name = name
        self.damage = damage
