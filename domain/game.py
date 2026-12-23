# -*- coding: utf-8 -*-

class Game:
    
    #constructor
    def __init__(self, game_id, name, genre, platform, rating):
        self.game_id = game_id
        self.name = name
        self.genre = genre
        self.platform = platform
        self.rating = rating
        
    #toString bij java
    def __str__(self):
        return (f"{self.game_id} - {self.name} | "
                f"{self.genre} | {self.platform} | "
                f"Rating: {self.rating}/10")
    