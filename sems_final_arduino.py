import serial
import time
import numpy as np
from stable_baselines3 import PPO

# ============================================
# 1. Connect to Arduino
# ============================================
arduino = serial.Serial('COM5', 9600, timeout=1)
time.sleep(2)
print("✅ Connected to Arduino!")

# ============================================
# 2. Load the trained PPO model
# ============================================
model = PPO.load("C:/Users/user/Desktop/ppo_energy_model")
print("✅ Model loaded!")

# ============================================
# 3. Send decision to Arduino
# ============================================
def send_decision(action_value):
    if action_value < 0.33:
        cmd = 'G'
        label = "LOW  → Green  🟢"
    elif action_value < 0.66:
        cmd = 'B'
        label = "MED  → Blue   🔵"
    else:
        cmd = 'R'
        label = "HIGH → Red    🔴"

    arduino.write(cmd.encode())
    print(f"Action: {action_value:.2f} | {label}")

# ============================================
# 4. Run the AI in a loop
# ============================================
print("\n--- SEMS is Running ---\n")

for step in range(20):
    # Simulate a state: [energy, temp, hour, price]
    obs = np.array([
        np.random.uniform(0, 1),   # energy
        np.random.uniform(0, 1),   # temperature
        np.random.uniform(0, 1),   # hour
        np.random.uniform(0, 1)    # price
    ], dtype=np.float32)

    # Get AI decision
    action, _ = model.predict(obs)
    action_value = float(np.clip(action[0], 0, 1))

    # Send to Arduino
    send_decision(action_value)
    time.sleep(2)

arduino.close()
print("\n✅ Done!")