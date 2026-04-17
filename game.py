import random

class Game:
    def __init__(self, bullets=1, lives=1):
        self.bullets_count = bullets
        self.max_lives = lives
        self.reset()

    def reset(self):
        
        self.bullet_positions = random.sample(range(1, 7), self.bullets_count)
        self.current_position = 1
        self.lives = self.max_lives
        self.alive = True

    def shot(self):
        if not self.alive:
            return "dead"
        
        if self.current_position in self.bullet_positions:
            self.lives -= 1
            if self.lives <= 0:
                self.alive = False
                return "boom"
            else:
               
                self.bullet_positions.remove(self.current_position)
                self.current_position += 1
                return "wounded"
        else:
            self.current_position += 1
            return 'empty'