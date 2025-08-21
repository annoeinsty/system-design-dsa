# Find the maximum subarray sum (Kadane's Algorithm)
def max_subarray(nums):
    max_sum = curr_sum = nums[0]
    for num in nums[1:]:
        curr_sum = max(num, curr_sum + num)
        max_sum = max(max_sum, curr_sum)
    return max_sum

print(max_subarray([1, -2, 3, 5, -1, 2]))
