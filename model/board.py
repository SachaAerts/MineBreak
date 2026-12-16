from model.dataclass.difficulty import Difficulty

class Board:
    def __init__(self, difficulty: Difficulty):
        self.cols = difficulty.cols
        self.rows = difficulty.rows

    # TODO: Créer le board de jeu dans init
    # TODO: Faire un algo qui permet de générer les mines et les chiffres dans le board