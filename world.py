# world.py
from enemy import Enemy

class World:
    def __init__(self):
        """
        Konstruktor für die Spielwelt.

        Attribute:
        - self.messages: Liste, in der Statusmeldungen gespeichert werden (z.B. "Enemy hit")
        - self.enemies: Liste von Gegner-Objekten (Enemy), die sich in der Welt befinden
        """
        self.messages = []

        # Zwei Gegner hinzufügen als Beispiel
        self.enemies = [
            Enemy(10, 10, hp=3),  # Gegner bei Position (10,10) mit 3 HP
            Enemy(15, 5, hp=2),   # Gegner bei Position (15,5) mit 2 HP
        ]

    def attack_tile(self, x, y, damage):
        """
        Prüft, ob auf der angegriffenen Kachel (x,y) ein Gegner steht,
        wendet Schaden an und entfernt ihn, wenn seine HP <= 0 sind.

        Parameter:
        - x, y: Koordinaten der Kachel, die angegriffen wird
        - damage: Schaden, der auf den Gegner angewendet wird
        """
        for enemy in self.enemies:
            if enemy.x == x and enemy.y == y:
                # Gegner trifft Schaden
                died = enemy.take_damage(damage)

                # Nachricht für Debug / Info speichern und ausgeben
                self.messages.append(f"Enemy hit at ({x},{y}), HP now {enemy.hp}")
                print(self.messages[-1])

                # Wenn Gegner tot, aus der Liste entfernen
                if died:
                    self.enemies.remove(enemy)

                # Angriff auf dieser Kachel abgeschlossen
                return
