from constants import SCORE_PER_SIZE, ASTEROID_MIN_RADIUS, ASTEROID_KINDS

class Scorekeeper:
    score = 0
    score_dict = {
        ASTEROID_MIN_RADIUS * i: ASTEROID_KINDS + 1 - i
        for i in range(1, ASTEROID_KINDS + 1)
        }

    @classmethod
    def increment(cls, radius):
        cls.score += SCORE_PER_SIZE * cls.score_dict.get(radius, 0)
    
    @classmethod
    def get_score(cls):
        return cls.score
    
    @classmethod
    def reset_score(cls):
        cls.score = 0