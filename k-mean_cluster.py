import matplotlib.pyplot as plt
import numpy as np
import time
import random as r

# Initialise data points

x_coords = [18, 18, 15, 13, 10, 10, 18, 18, 19, 11, 20, 56, 52, 53, 51, 55, 57, 48, 53, 53, 54, 56, 75, 70, 76, 77, 74, 72, 74, 70, 80, 71, 79, 76, 73, 21, 1, 96, 82]
y_coords = [5, 5, 4, 8, 3, 3, 12, 10, 10, 12, 3, 67, 71, 71, 66, 72, 65, 73, 67, 72, 63, 72, 25, 28, 26, 20, 18, 28, 19, 28, 28, 21, 28, 26, 19, 35, 9, 60, 65]

# Initialise centroids
class centroid:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.closest_x = []
        self.closest_y = []
    
    def reset(self):
        self.closest_x = []
        self.closest_y = []
    
    def add_point(self, point_index):
        self.closest_x.append(x_coords[point_index])
        self.closest_y.append(y_coords[point_index])
    
    def adjust_position(self):
        try:
            average_x = sum(self.closest_x)/len(self.closest_x)
            average_y = sum(self.closest_y)/len(self.closest_y)
            change = ((abs(self.x-average_x)**2)+(abs(self.y-average_y)**2))**0.5
        except ZeroDivisionError:
            average_x = self.x
            average_y = self.y
            change = 0
        self.x = average_x
        self.y = average_y
        self.reset()
        return change
    
    def __str__(self):
        output = f"X: {self.x}\nY: {self.y}\nClosest Points:\n"
        for i in range(len(self.closest_x)):
            output += f"{self.closest_x[i]}, {self.closest_y[i]}\n"
        return output

k_points = int(input("Groups: "))
centroids = []
initial_points = []
for i in range(k_points):
    initial_point_selection = r.randint(0, len(x_coords))
    while initial_point_selection in initial_points:
        initial_point_selection = r.randint(0, len(x_coords))
    initial_points.append(initial_point_selection)
    centroids.append(centroid(x_coords[initial_point_selection], y_coords[initial_point_selection]))

for i in centroids:
    print(i)

print("-"*80)

# Group points to centroids
def group_points():
    for p in range(len(x_coords)):
        closest_distance = 9999
        for c in centroids:
            distance = ((abs(c.x-x_coords[p])**2)+(abs(c.y-y_coords[p])**2))**0.5
            if distance < closest_distance:
                closest_distance = distance
                closest_centroid = c
        closest_centroid.add_point(p)

# Run k-mean cluster
epochs = input("Epochs: ")
start_timestamp = time.time()
if epochs != "":
    for epoch in range(int(epochs)):
        group_points()
        for c in centroids:
            c.adjust_position()
        print(f"Epoch: {epoch} Done!")
else:
    change = 1
    while change != 0:
        change = 0
        group_points()
        for c in centroids:
            change += c.adjust_position()
        print(f"Epoch Done! Change: {change}")

end_timestamp = time.time()

group_points()
for i in centroids:
    print(i)

print(f"Completed in {end_timestamp-start_timestamp}")

# Plot scatter of points
fig, axs = plt.subplots(num="k-mean cluster")

centroid_x_coords = []
centroid_y_coords = []
for c in centroids:
    centroid_x_coords.append(c.x)
    centroid_y_coords.append(c.y)
    colour = str(hex(256//len(centroids)*(centroids.index(c)+1)))[2:]
    plt.scatter(c.closest_x, c.closest_y)

plt.scatter(centroid_x_coords, centroid_y_coords, marker="*", c="#ff0000")
plt.show()