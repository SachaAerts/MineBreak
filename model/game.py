from model.dataclass.difficulty import Difficulty

class Game:
    def __init__(self, difficulty: Difficulty):
        self.difficulty = difficulty
        self.flag_number = difficulty.mines
        self.timer = 0
        # TODO: Créer une classe pour le board

    # TODO: Créer une fonction pour incrémenter le timer

