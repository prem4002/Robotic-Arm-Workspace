import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull

points = np.loadtxt("workspace_points.csv", delimiter=",")

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.scatter(points[:,0], points[:,1], points[:,2],
           s=1, alpha=0.3)

hull = ConvexHull(points)

for simplex in hull.simplices:
    ax.plot(points[simplex, 0],
            points[simplex, 1],
            points[simplex, 2],
            'r-')

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.title("xArm6 Workspace (MoveIt FK)")
plt.show()

xmin, ymin, zmin = points.min(axis=0)
xmax, ymax, zmax = points.max(axis=0)

print("\nBounding Box Dimensions:")
print("Width (X):", xmax - xmin)
print("Depth (Y):", ymax - ymin)
print("Height (Z):", zmax - zmin)
print("Convex Hull Volume:", hull.volume)

xmin, ymin, zmin = points.min(axis=0)
xmax, ymax, zmax = points.max(axis=0)

width  = xmax - xmin
depth  = ymax - ymin
height = zmax - zmin

bbox_volume = width * depth * height

print("\n===== WORKSPACE DIMENSIONS =====")
print(f"X range: {xmin:.3f} to {xmax:.3f}  → Width  = {width:.3f} m")
print(f"Y range: {ymin:.3f} to {ymax:.3f}  → Depth  = {depth:.3f} m")
print(f"Z range: {zmin:.3f} to {zmax:.3f}  → Height = {height:.3f} m")

print("\nBounding Box Volume:", bbox_volume, "m^3")
print("Convex Hull Volume:", hull.volume, "m^3")

# Draw bounding box
import itertools

#corners of box for visualisatin
corners = np.array(list(itertools.product(
    [xmin, xmax],
    [ymin, ymax],
    [zmin, zmax]
)))

#box edges
edges = [
    (0,1),(0,2),(0,4),
    (1,3),(1,5),
    (2,3),(2,6),
    (3,7),
    (4,5),(4,6),
    (5,7),
    (6,7)
]

for edge in edges:
    ax.plot(
        [corners[edge[0]][0], corners[edge[1]][0]],
        [corners[edge[0]][1], corners[edge[1]][1]],
        [corners[edge[0]][2], corners[edge[1]][2]],
        'g-'
    )