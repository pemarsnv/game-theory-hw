from BaseAgent import BaseAgent

import numpy as np
import os

class LAAgent(BaseAgent):
    
    def __init__(self, env, total_episodes=300, alpha=0.1, rho=0.00, initial_p_c=0.5):
        
        super().__init__(env, total_episodes)
        
        self.alpha = alpha                     # Reward step size
        self.rho = rho                         # Penalty step size, rho = 0
        self.p_C = initial_p_c                 # Initial probability of cooperating (stay silent)
        self.eta = 0.1  
        
        self.R_bar = None
        self.step_count = 0

    def act(self, state, explore):
    
        if np.random.rand() < self.p_C:
            return 0 
        else:
            return 1
    
    def save_model(self, name="la_agent_pC.npy"):
        if self.rho == 0.0:
            name = f"lri_{name}"
        else:
            name = f"lrp_{name}"
        np.save(name, self.p_C)
        print("Training completed. Writing model to "+name)

    def load_model(self, name="la_agent_pC.npy"):
        
        if self.rho == 0.0:
            name = f"lri_{name}"
        else:
            name = f"lrp_{name}"
            
        if not os.path.exists(name):
            print(f"Warning: Model file {name} not found. Using untrained model.")
            return False
        
        self.p_C = np.load(name)
        print("Reading model from "+name)
    
    def update(self, obs, action, reward, next_obs, done):
        """
        Update function
        """
        if self.R_bar is None: self.R_bar = reward

        if action == 0: 
            if (reward > self.R_bar): 
                self.p_C += self.alpha * (1 - self.p_C)
        else:
            if (reward > self.R_bar):  
                self.p_C -= self.alpha * self.p_C

        self.p_C = np.clip(self.p_C, 0.0, 1.0)

        self.R_bar = (1 - self.eta) * self.R_bar + self.eta * reward 
        
        if done: self.step_count += 1