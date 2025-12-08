 # 1) Two Sum II (Sorted Array)
def twoSum(numbers, target):
    l, r = 0, len(numbers)-1
    while l < r:
        if numbers[l] + numbers[r] == target:
            return [l+1, r+1]      # 1-based index
        elif numbers[l] + numbers[r] < target:
            l += 1
        else:
            r -= 1
#2)Remove Duplicates from Sorted Array
def removeDuplicates(nums):
    if not nums: return 0
    i = 0
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]
    return i + 1

#3)Move Zeroes to End
def moveZeroes(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


#4)Subarray with Given Sum
def subarraySum(arr, target):
    l = 0
    curr = 0
    for r in range(len(arr)):
        curr += arr[r]
        while curr > target and l <= r:
            curr -= arr[l]
            l += 1
        if curr == target:
            return arr[l:r+1]
    return []

# 5)Container With Most Water
def maxArea(height):
    l, r = 0, len(height)-1
    ans = 0
    while l < r:
        area = min(height[l], height[r]) * (r - l)
        ans = max(ans, area)
        if height[l] < height[r]:
            l += 1
        else:
            r -= 1
    return ans
  
