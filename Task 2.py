import numpy as np

#np.random.speed(7)

marks =np.random.randint(30,100,size =(40,5))

marks_batches = marks.reshape(4,10,5)

marks_ravel = marks.ravel()

marks_flat  = marks.flatten()

print(marks_batches.shape)
print(marks_ravel.shape)
print(marks_flat.shape)


original_value = marks[0, 0]

marks_ravel[0] = 0
assert marks[0, 0] == 0

marks[0, 0] = original_value

marks_flat[0] = 0
assert marks[0, 0] == original_value

print("All assertions passed!")

