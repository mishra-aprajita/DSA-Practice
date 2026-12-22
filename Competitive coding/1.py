# Q2. Array / Matrix (8 Marks)
arr = [4, -3, 5, -2, -1, 6, -8, 2]

currentSum = 0
maxSum = arr[0]

for i in range(len(arr)):
    currentSum += arr[i]

    maxSum = max(maxSum, currentSum)

    if currentSum < 0:
        currentSum = 0

print("Maximum Subarray Sum:", maxSum)
