import gymnasium as gym
import time

env = gym.make("MountainCar-v0", render_mode="human")
obs, info = env.reset()

for step in range(20):
    action = env.action_space.sample()
    obs, reward, done, truncated, info = env.step(action)
    time.sleep(0.1)
    if done or truncated:
        obs, info = env.reset()

env.close()
