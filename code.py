import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter  # <-- fixed import

# Read the CSV file
data = pd.read_csv("cones.csv")

# Separate blue and yellow cones
blue = data[data["color"] == "blue"][["x", "y"]].values
yellow = data[data["color"] == "yellow"][["x", "y"]].values

# Find approximate center of the track
all_points = np.vstack((blue, yellow))
center_x = np.mean(all_points[:, 0])
center_y = np.mean(all_points[:, 1])
center = np.array([center_x, center_y])

# Function to sort points by angle around center
def sort_by_angle(points, center):
    angles = []
    for p in points:
        dx = p[0] - center[0]
        dy = p[1] - center[1]
        angle = np.arctan2(dy, dx)
        angles.append(angle)
    angles = np.array(angles)
    order = np.argsort(angles)
    return points[order]

# Sort blue and yellow cones
blue_sorted = sort_by_angle(blue, center)
yellow_sorted = sort_by_angle(yellow, center)

# Find centerline by pairing cones
count = min(len(blue_sorted), len(yellow_sorted))
centerline = []

for i in range(count):
    bx, by = blue_sorted[i]
    yx, yy = yellow_sorted[i]
    mid_x = (bx + yx) / 2
    mid_y = (by + yy) / 2
    centerline.append([mid_x, mid_y])

centerline = np.array(centerline)

# Close the loop
centerline = np.vstack((centerline, centerline[0]))

# Check direction using signed area
def signed_area(points):
    area = 0
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        area += (x1 * y2 - x2 * y1)
    return area

if signed_area(centerline) < 0:
    centerline = centerline[::-1]

# Plot cones and centerline
plt.scatter(blue[:, 0], blue[:, 1], color="blue", label="Blue cones")
plt.scatter(yellow[:, 0], yellow[:, 1], color="gold", label="Yellow cones")
plt.plot(centerline[:, 0], centerline[:, 1], color="black", label="Centerline")
plt.axis("equal")
plt.legend()
plt.show()

# Animate a moving point on centerline
fig, ax = plt.subplots()
ax.set_aspect("equal")
ax.scatter(blue[:, 0], blue[:, 1], color="blue")
ax.scatter(yellow[:, 0], yellow[:, 1], color="gold")
ax.plot(centerline[:, 0], centerline[:, 1], color="black")

dot, = ax.plot([], [], "ro")  # moving point

def update(i):
    dot.set_data(centerline[i][0], centerline[i][1])
    return dot,

# Create animation writer
writer = FFMpegWriter(fps=20)

ani = FuncAnimation(
    fig,
    update,
    frames=len(centerline),
    interval=50
)

# Save animation
ani.save("centerline.mp4", writer=writer)
plt.show()
