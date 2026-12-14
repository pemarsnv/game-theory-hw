from BaseAgent import BaseAgent
from stable_baselines3 import DQN
import numpy as np
import os

class RLAgent(BaseAgent):
    
    def __init__(self, env, total_episodes=300):
        
        super().__init__(env, total_episodes)
        
        self.model = DQN(
            "MlpPolicy",
            env,
            verbose=1,
            learning_rate=1e-3,
            buffer_size=10000,
            learning_starts=50,
            batch_size=32,
            tau=0.05,
            gamma=0.95,
            train_freq=1,
            gradient_steps=1,
            target_update_interval=10,
            exploration_fraction=0.5,     
            exploration_initial_eps=1.0,   
            exploration_final_eps=0.05,    
        )
        
        self.total_timesteps = total_episodes
        self.episodes = 0
        self.steps = 0
        
        self.model._setup_learn(
            total_timesteps=self.total_timesteps,
            callback=None,
            reset_num_timesteps=True,
            tb_log_name="DQN",
            progress_bar=False
        )
    
    def act(self, state, explore):

        if not isinstance(state, np.ndarray): state = np.array(state)
        
        if explore:
            action, _ = self.model.predict(state, deterministic=False)
        else:
            action, _ = self.model.predict(state, deterministic=True)
        
        if isinstance(action, np.ndarray):
            action = int(action.item())
        else:
            action = int(action)
        
        return action
    
    def update(self, obs, action, reward, next_obs, done):
        """Called by run_simulation after each step during training"""
        
        # Check format 
        if not isinstance(obs, np.ndarray):
            obs = np.array(obs)
        if not isinstance(next_obs, np.ndarray):
            next_obs = np.array(next_obs)
        
        if not isinstance(action, np.ndarray): action = np.array([action])
        
        self.model.replay_buffer.add(
            obs, 
            next_obs, 
            action,
            np.array([reward]), 
            np.array([done]),
            [{}]
        )
        
        self.steps += 1
        self.model.num_timesteps = self.steps
        
        progress_remaining = 1.0 - (self.steps / self.total_timesteps)
        self.model.exploration_rate = self.model.exploration_schedule(progress_remaining)
        
        # Train if we have enough samples
        if self.model.replay_buffer.size() >= self.model.learning_starts:
            self.model.train(gradient_steps=self.model.gradient_steps, batch_size = self.model.batch_size)
            
        if self.steps % self.model.target_update_interval == 0:
                self.model._on_step()
        
        if done:
            self.episodes += 1
    
    def save_model(self, name="dqn_pd_agent"):
        self.model.save(name)
        print(f"Training completed. Model saved to {name}")
    
    def load_model(self, name="dqn_pd_agent"):
        
        if not os.path.exists(f"{name}.zip"):
            print(f"Warning: Model file {name}.zip not found. Using untrained model.")
            return False
        
        self.model = DQN.load(name, env=self.env)
        print(f"Model loaded successfully from {name}")
        return True