import numpy as np

class Formation():
    
    def __init__(self):
        self.formations = {
            "balanced": self.formation_balanced,
            "attacking": self.formation_attacking,
            "defensive": self.formation_defensive,
            "counter_attack": self.formation_counter_attack
        }
        self.current_formation = "balanced"
        
    def GenerateBasicFormation(self):
        # Goalkeeper stays on goal line
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-8, -3]),
            3: np.array([-8, 3]),
            4: np.array([-2, -2]),
            5: np.array([-2, 2])
        }
        return positions
    
    def GenerateAttackingFormation(self):
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-4, -2]),
            3: np.array([-4, 2]),
            4: np.array([6, -3]),
            5: np.array([6, 3])
        }
        return positions
    
    def GenerateBalancedFormation(self):
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-8, -2]),
            3: np.array([-8, 2]),
            4: np.array([0, -3]),
            5: np.array([0, 3])
        }
        return positions
    
    def GenerateDefensiveFormation(self):
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-11, -2]),
            3: np.array([-11, 2]),
            4: np.array([-6, -3]),
            5: np.array([-6, 3])
        }
        return positions
    
    def GeneratePressingFormation(self):
        # Goalkeeper comes out slightly
        goalkeeper_pos = np.array([-13.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-2, -2]),
            3: np.array([-2, 2]),
            4: np.array([4, -2]),
            5: np.array([4, 2])
        }
        return positions
    
    def GenerateCounterAttackFormation(self):
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-1, -1]),
            3: np.array([-1, 1]),
            4: np.array([8, -2]),
            5: np.array([8, 2])
        }
        return positions
    
    def select_formation_by_context(self, ball_position, team_possession, opponent_pressure):
        ball_x = ball_position[0]
        
        if team_possession and ball_x > 5:
            self.current_formation = "attacking"
            return self.GenerateAttackingFormation()
        elif team_possession and ball_x > -3:
            self.current_formation = "pressing"
            return self.GeneratePressingFormation()
        elif not team_possession and ball_x > 3:
            self.current_formation = "pressing"
            return self.GeneratePressingFormation()
        elif not team_possession and ball_x < -8:
            self.current_formation = "defensive" 
            return self.GenerateDefensiveFormation()
        else:
            self.current_formation = "balanced"
            return self.GenerateBalancedFormation()
    
    def GenerateBalancedFormation(self):
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-10, -2]),
            3: np.array([-10, 2]),
            4: np.array([-5, -3]),
            5: np.array([-5, 3])
        }
        return positions
    
    def GenerateDefensiveFormation(self):
        goalkeeper_pos = np.array([-14.5, 0])
        
        positions = {
            1: goalkeeper_pos,
            2: np.array([-12, -2]),
            3: np.array([-12, 2]),
            4: np.array([-8, -3]),
            5: np.array([-8, 3])
        }
        return positions
    
    def select_formation_by_context(self, ball_position, team_possession, opponent_pressure):
        ball_x = ball_position[0]
        
        if team_possession and ball_x > 0:
            self.current_formation = "attacking"
            return self.GenerateAttackingFormation()
        elif not team_possession and ball_x < -8:
            self.current_formation = "defensive" 
            return self.GenerateDefensiveFormation()
        else:
            self.current_formation = "balanced"
            return self.GenerateBalancedFormation()
    
    def get_goalkeeper_position(self, ball_position, emergency_mode=False):
        goal_x = -14.5
        
        if emergency_mode:
            return np.array([goal_x + 0.5, np.clip(ball_position[1], -1.0, 1.0)])
        else:
            ball_angle_factor = np.clip(ball_position[1] * 0.6, -1.0, 1.0)
            return np.array([goal_x, ball_angle_factor])
    
    def formation_balanced(self):
        formation = [
            np.array([-13.5, 0]),
            np.array([-7, -2.5]),
            np.array([-2, 0]),
            np.array([5, -1.5]),
            np.array([10, 1.5])
        ]
        return formation
    
    def formation_attacking(self):
        formation = [
            np.array([-13.5, 0]),
            np.array([-8, 0]),
            np.array([-3, -1]),
            np.array([7, -2]),
            np.array([9, 2.5])
        ]
        return formation
    
    def formation_defensive(self):
        formation = [
            np.array([-13.5, 0]),
            np.array([-9, -2.5]),
            np.array([-9, 2.5]),
            np.array([-4, 0]),
            np.array([8, 0])
        ]
        return formation
    
    def formation_counter_attack(self):
        formation = [
            np.array([-13.5, 0]),
            np.array([-8, -2]),
            np.array([2, -3]),
            np.array([4, 0]),
            np.array([6, 3])
        ]
        return formation
    
    def select_formation_by_context(self, ball_position, team_possession, opponent_pressure):
        if team_possession and ball_position[0] > 0:
            self.current_formation = "attacking"
        elif not team_possession and ball_position[0] < -5:
            self.current_formation = "defensive"
        elif not team_possession and ball_position[0] > 5:
            self.current_formation = "counter_attack"
        else:
            self.current_formation = "balanced"
        
        return self.GenerateBasicFormation()

def GenerateBasicFormation():
    formation_manager = Formation()
    return formation_manager.formation_balanced()