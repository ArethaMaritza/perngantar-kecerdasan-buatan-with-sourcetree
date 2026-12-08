import numpy as np

P = np.array([[100, 150],
              [80, 200]])

T = np.array([[-1, 0],
              [0, 1]])

# Menghitung determinan
print("Determinan T:")
print(np.linalg.det(T))

# Menghitung invers
print("Invers T:")
print(np.linalg.inv(T))

# Perkalian T x P
print("Hasil T x P:")
print(T @ P)

# Perkalian T invers x P
print("Hasil T invers x P:")
print(np.linalg.inv(T) @ P)