import numpy as np

a = np.array([3.0, 4.0])
b = np.array([4.0, -3.0])

print("NumPy version:", np.__version__)

print("Vector A:", a)
print("Vector B:", b)

norm_a = np.linalg.norm(a)
norm_b = np.linalg.norm(b)

print("Norm A:", norm_a)
print("Norm B:", norm_b)

dot = np.dot(a, b)
print("Dot product:", dot)

cosine = dot / (norm_a * norm_b)
print("Cosine similarity:", cosine)

normalized_a = a / norm_a
print("Normalized A:", normalized_a)
