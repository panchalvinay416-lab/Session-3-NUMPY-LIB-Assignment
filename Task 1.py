
import numpy as np

np.random.seed(7)

marks = np.random.randint(40, 100, size=(40, 5))

retest_marks = marks + np.random.randn(40, 5) * 3

fee_inr = np.random.randint(5000, 15000, size=40)

arrays = {
    "marks": marks,
    "retest_marks": retest_marks,
    "fee_inr": fee_inr
}

print("Array Attributes Table")
print("-" * 90)

print(f"{'Array':<15} {'ndim':<8} {'shape':<15} {'size':<8} {'dtype':<12} {'itemsize':<12} {'nbytes':<10}")

for name, arr in arrays.items():
    print(f"{name:<15} {arr.ndim:<8} {str(arr.shape):<15} {arr.size:<8} {str(arr.dtype):<12} {arr.itemsize:<12} {arr.nbytes:<10}")

    assert arr.nbytes == arr.size * arr.itemsize

print("\nAll assertions passed!")
