import matplotlib.pyplot as plt
import numpy as np

# JEE Physics: Motion under Gravity (1D Motion)
print("🚀 Launching Physics Simulator...")

# Initial values
u = 20.0  # Initial velocity (20 m/s upar ki taraf)
g = 9.8   # Gravity (9.8 m/s^2 neeche ki taraf)

# Total time of flight (Kab ball wapas zameen par aayegi: T = 2u/g)
total_time = (2 * u) / g 
t = np.linspace(0, total_time, 100) # 0 se total time tak 100 points banayenge

# Jadui Formula (2nd Equation of Motion)
# S = ut - (1/2)gt^2
displacement = (u * t) - (0.5 * g * (t ** 2))

# Graph ko sundar banane ka code
plt.figure(figsize=(8, 5))
plt.plot(t, displacement, color='red', linewidth=2.5, label='Ball Trajectory')

# Design and Labels
plt.title("JEE Physics: 1D Motion under Gravity 🚀", fontsize=14, fontweight='bold')
plt.xlabel("Time (seconds)", fontsize=12)
plt.ylabel("Height (meters)", fontsize=12)
plt.axhline(0, color='black', linewidth=1.5, linestyle='--') # Zameen (Ground)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()

# Graph show karo!
print("Dekho screen par graph pop-up hoga!")
plt.show()
