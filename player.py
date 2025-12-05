import pygame
import time

class Player:
    def __init__(self, x, y):
        """
        Konstruktor für den Spieler.

        Parameter:
        - x, y: Startposition des Spielers auf dem Grid (nicht Pixel!)

        Attribute:
        - dir_x, dir_y → Richtung, in die der Spieler schaut (1, 0, -1)
        - weapon → aktuelle Waffe, None wenn keine Waffe
        - is_attacking → Flag, ob Spieler gerade angreift
        - attack_time → Zeitpunkt des Angriffs (pygame.time.get_ticks())
        - attack_duration → Dauer des Angriffs in Millisekunden
        - attack_rect → Position der Attack-Hitbox (für Animation / Kollision)
        """
        self.x = x
        self.y = y
        self.dir_x = 0
        self.dir_y = 1  # standardmäßig nach unten schauen
        self.weapon = None

        # Attack Animation
        self.is_attacking = False
        self.attack_time = 0
        self.attack_duration = 150  # Dauer des Angriffs in ms
        self.attack_rect = None  # Hitbox der Attacke

    def set_direction(self, dx, dy):
        """
        Richtung ändern (für Bewegung oder Angriffe).

        Parameter:
        - dx, dy: Richtung auf dem Grid (-1, 0, 1)

        Einschränkung: Spieler kann nur horizontal oder vertikal schauen,
        nicht diagonal.
        """
        if dx != 0:
            dy = 0  # horizontal hat Vorrang
        elif dy != 0:
            dx = 0  # vertikal
        self.dir_x = dx
        self.dir_y = dy

    def attack(self, world):
        """
        Spieler führt einen Angriff aus.

        Parameter:
        - world: World-Objekt, in dem der Angriff überprüft wird

        Ablauf:
        - Prüfen, ob der Spieler eine Waffe hat
        - Prüfen, ob er gerade nicht angreift
        - Angriff starten (is_attacking=True)
        - Angriff auf das Tile in Blickrichtung ausführen
        - Attack-Rect für die Animation speichern
        """
        if not self.weapon:
            return  # keine Waffe → kein Angriff möglich

        if self.is_attacking:
            return  # doppelter Angriff blocken

        # Angriff starten
        self.is_attacking = True
        self.attack_time = pygame.time.get_ticks()

        target_x = self.x + self.dir_x
        target_y = self.y + self.dir_y

        # Angriff auf die Welt anwenden (Schaden an Gegnern)
        world.attack_tile(target_x, target_y, self.weapon.damage)

        # Attack-Rect speichern für die Animation im main loop
        self.attack_rect = (target_x, target_y)

    def update(self):
        """
        Update-Methode, die z.B. Animationen steuert.

        Hier:
        - Prüfen, ob der Angriff vorbei ist
        - Wenn Angriff abgelaufen → is_attacking=False und Attack-Hitbox entfernen
        """
        if self.is_attacking:
            now = pygame.time.get_ticks()
            if now - self.attack_time > self.attack_duration:
                self.is_attacking = False
                self.attack_rect = None
