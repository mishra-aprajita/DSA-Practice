from typing import List


def trap(height: List[int]) -> int:
  l, r, left_max, right_max, water = 0, len(height) - 1, 0, 0, 0

  while l < r:
    if height[l] < height[r]:
      left_max = max(left_max, height[l])
      water += left_max - height[l]
      l += 1
    else:
      right_max = max(right_max, height[r])
      water += right_max - height[r]
      r -= 1

  return water


if __name__ == "__main__":
  print(trap([3, 0, 2, 0, 4]))  # 7
  print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # 6
  print(trap([4, 2, 0, 3, 2, 5]))  # 9