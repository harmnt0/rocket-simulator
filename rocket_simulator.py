import random
import matplotlib.pyplot as plt

print("Rocket Flight Simulator\n")

try:
    mass = float(input("Enter mass (kg): "))
    thrust = float(input("Enter thrust (N): "))
    burn_time = float(input("Enter burn time (s): "))
    runs = int(input("How many simulations: "))
except:
    print("Invalid input")
    exit()

if mass <= 0 or thrust <= 0 or burn_time <= 0 or runs <= 0:
    print("All values must be positive")
    exit()

g = 9.81
dt = 0.05
drag_coeff = 0.02

all_max_heights = []
all_runs_data = []

# color palette (so every run looks different)
colors = ["red", "blue", "green", "orange", "purple", "cyan", "magenta", "yellow", "brown", "pink"]

for i in range(runs):
    velocity = 0
    height = 0
    time = 0

    max_height = 0
    apogee_time = 0

    time_list = []
    height_list = []

    actual_thrust = thrust + random.uniform(-5, 5)

    if actual_thrust <= mass * g:
        print(f"\nRun {i+1}: not enough thrust to lift off")
        continue

    while height >= 0:
        drag = drag_coeff * velocity * abs(velocity)

        if time <= burn_time:
            force = actual_thrust - (mass * g) - drag
        else:
            force = -(mass * g) - drag

        acceleration = force / mass
        velocity += acceleration * dt
        height += velocity * dt
        time += dt

        if height < 0:
            break

        if height > max_height:
            max_height = height
            apogee_time = time

        time_list.append(time)
        height_list.append(height)

    all_max_heights.append(max_height)
    all_runs_data.append((time_list, height_list, apogee_time, max_height))

    print(f"\nRun {i+1}")
    print(f"  Thrust used: {round(actual_thrust,1)} N")
    print(f"  Max Height:  {round(max_height,1)} m")
    print(f"  Apogee Time: {round(apogee_time,1)} s")
    print(f"  Flight Time: {round(time,1)} s")

if len(all_max_heights) == 0:
    print("\nNo successful runs")
    exit()

best_height = max(all_max_heights)
avg_height = sum(all_max_heights) / len(all_max_heights)

print("\nSummary:")
print(f"  Best Height:    {round(best_height,1)} m")
print(f"  Average Height: {round(avg_height,1)} m")

# --- plotting ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

for i, (t, h, apogee_t, max_h) in enumerate(all_runs_data):

    color = colors[i % len(colors)]

    velocity_list = [0]
    for j in range(1, len(h)):
        v = (h[j] - h[j-1]) / dt
        velocity_list.append(v)

    # height graph
    ax1.plot(t, h, color=color, linewidth=2,
             label=f"Run {i+1} ({round(max_h,1)} m)")
    ax1.scatter(apogee_t, max_h, color=color)

    # velocity graph
    ax2.plot(t, velocity_list, color=color, linewidth=2,
             label=f"Run {i+1}")

ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Height (m)")
ax1.set_title("Height vs Time")
ax1.legend()
ax1.grid()

ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Velocity (m/s)")
ax2.set_title("Velocity vs Time")
ax2.legend()
ax2.grid()

plt.tight_layout()
plt.show()