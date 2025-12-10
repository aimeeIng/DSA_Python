## Day1

def two_sum(nums, target):
   
    complements = {} 
    
    for index, num in enumerate(nums):
        complement = target - num
        
        # Check if the required complement is already in the map
        if complement in complements:
            # Found the pair! Return the current index and the complement's index
            return [complements[complement], index]
        
        # If not found, add the current number and its index to the map
        complements[num] = index
        
    return None

# Example Usage
nums1 = [2, 7, 11, 15]
target1 = 9
print(f"Input: {nums1}, Target: {target1} -> Result: {two_sum(nums1, target1)}") 
# Output: [0, 1] (Since 2 + 7 = 9)

nums2 = [3, 2, 4]
target2 = 6
print(f"Input: {nums2}, Target: {target2} -> Result: {two_sum(nums2, target2)}") 
# Output: [1, 2] (Since 2 + 4 = 6)


## Day2

def max_subarray(nums):
    
    if not nums:
        return 0

    # Initialize the maximum sum found so far and the current sum of the subarray
    # to the first element.
    max_so_far = nums[0]
    current_max = nums[0]
    
    # Iterate through the array starting from the second element
    for i in range(1, len(nums)):
        num = nums[i]
        
        current_max = max(num, current_max + num)
        
        # Update the overall maximum sum found so far
        max_so_far = max(max_so_far, current_max)
        
    return max_so_far

# Example Usage
nums3 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(f"Input: {nums3} -> Max Subarray Sum: {max_subarray(nums3)}") 
# Output: 6 (The subarray [4, -1, 2, 1] has the largest sum)

nums4 = [1]
print(f"Input: {nums4} -> Max Subarray Sum: {max_subarray(nums4)}") 
# Output: 1

nums5 = [5, 4, -1, 7, 8]
print(f"Input: {nums5} -> Max Subarray Sum: {max_subarray(nums5)}") 
# Output: 23