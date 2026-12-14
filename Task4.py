import numpy as np 


fee_inr  =np.arange(1000,1040)

print("Original Fee:")
print(fee_inr)
print("Original Size:",fee_inr.size)



seat_fees = np.resize(fee_inr,(45,))

print("\nSeat Fees:")
print(seat_fees)


print("Seat Fees Size:", seat_fees.size)
print("Seat Fees Nbytes:", seat_fees.nbytes)

fee_copy = fee_inr.copy()

fee_copy.resize(45, refcheck=False)

print("\nFee Copy:")
print(fee_copy)

print("Fee Copy Size:", fee_copy.size)
print("Fee Copy Nbytes:", fee_copy.nbytes)

assert np.array_equal(seat_fees[40:], fee_inr[:5])

assert np.array_equal(fee_copy[40:], np.zeros(5))

print("\nAll assertions passed!")