"""Scoring rules."""


class GameEngine:
    def __init__(self, player):
        self.player_id, self.username, self.score, self.xp, self.level = player
        self.lives, self.streak = 3, 0

    def correct_answer(self, points=100):
        self.score += points
        self.xp += points
        self.streak += 1
        if self.streak == 3:          # one-time streak bonus
            self.xp += 50

    def wrong_answer(self):
        self.score = max(0, self.score - 25)
        self.lives -= 1
        self.streak = 0

    def use_hint(self):
        self.score = max(0, self.score - 50)

    def complete_level(self):
        self.score += 250
        self.xp += 250
        self.level += 1

    def game_over(self):
        return self.lives <= 0
