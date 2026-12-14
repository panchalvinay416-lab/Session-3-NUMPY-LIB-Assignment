import numpy as np


np.random.seed(7)
marks = np.random.randint(30, 100, size=(40, 5))

print("Original Marks:")
print(marks)
print("Original Shape:", marks.shape)


marks_batches = marks.reshape(4, 10, 5)

print("\nMarks Batches:")
print("Shape:", marks_batches.shape)


marks_ravel = marks.ravel()

print("\nMarks Ravel:")
print("Shape:", marks_ravel.shape)


marks_flat = marks.flatten()

print("\nMarks Flatten:")
print("Shape:", marks_flat.shape)



original_value = marks[0, 0]

marks_ravel[0] = 0

assert marks[0, 0] == 0

print("\nRavel changes original marks: True")


marks[0, 0] = original_value

marks_flat[0] = 0

assert marks[0, 0] == original_value

print("Flatten does not change original marks: True")



marks_by_subject = marks.T

print("\nMarks By Subject:")
print("ndim:", marks_by_subject.ndim)
print("shape:", marks_by_subject.shape)



marks_subject_batch = np.transpose(marks_batches, (2, 0, 1))

print("\nMarks Subject Batch:")
print("ndim:", marks_subject_batch.ndim)
print("shape:", marks_subject_batch.shape)


assert marks_by_subject.shape == (5, 40)

assert marks_subject_batch.shape == (5, 4, 10)

print("\nAll assertions passed!")




