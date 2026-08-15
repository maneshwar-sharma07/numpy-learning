import numpy as np

student_marks=np.array([56,92,74,88,91,45,99,81,67,95])

k=5

top_marks=np.argpartition(student_marks,-k)[-k:]
top_5_indices=top_marks[np.argsort(-student_marks[top_marks])]
top_5_marks=student_marks[top_5_indices]
print(top_5_indices)
print(top_5_marks)