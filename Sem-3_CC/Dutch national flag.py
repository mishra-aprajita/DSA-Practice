from typing import List

def sort_colors(nums: List[int]) -> None:
  low, mid, high = 0, 0, len(nums) - 1

  while mid <= high:
    if nums[mid] == 0:
      nums[low], nums[mid] = nums[mid], nums[low]
      low, mid = low + 1, mid + 1
    elif nums[mid] == 2:
      nums[mid], nums[high] = nums[high], nums[mid]
      high -= 1
    else:
      mid += 1

if __name__ == "__main__":
  a = [2, 0, 2, 1, 1, 0]
  sort_colors(a)
  print(a)  # [0, 0, 1, 1, 2, 2]

  b = [2, 0, 1]
  sort_colors(b)
  print(b)  # [0, 1, 2]

  c = [1, 2, 0, 1, 0, 2, 2]
  sort_colors(c)
  print(c)  # [0, 0, 1, 1, 2, 2, 2]
  