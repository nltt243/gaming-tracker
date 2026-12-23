# -*- coding: utf-8 -*-

class Speelsessie:
    
    
    def __init__(self, session_id, game_id, date, 
                 duration_minutes, remark=""):
        
        self.session_id = session_id
        self.game_id = game_id
        self.date = date
        self.duration_minutes = duration_minutes
        self.remark = remark
        
    def bereken_uren(self):
        return self.duration_minutes/60
    
    def __str__(self):
        return (
            f"Session {self.session_id} | "
            f"Game {self.game_id} | "
            f"Date of gamesession: {self.date} | "
            f"{self.duration_minutes} minutes | "
            f"{self.remark}")
    
        