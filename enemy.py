class Enemy:
    def __init__(self, x, y, hp=3):
        """
        Konstruktor für einen Gegner.

        Parameter:
        - x, y: Grid-Position des Gegners
        - hp: Lebenspunkte (Hitpoints), Standard = 3

        self.x, self.y → aktuelle Position auf der Karte
        self.hp → aktuelle Lebenspunkte
        """
        self.x = x
        self.y = y
        self.hp = hp

    def take_damage(self, dmg):
        """
        Gegner nimmt Schaden.

        Parameter:
        - dmg: Integer, wie viel Schaden der Gegner bekommt

        Reduziert die Lebenspunkte um dmg.
        Gibt True zurück, wenn der Gegner dadurch stirbt (hp <= 0), sonst False.
        """
        self.hp -= dmg       # Lebenspunkte reduzieren
        return self.hp <= 0  # True, wenn Gegner tot, sonst False
