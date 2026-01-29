def remove_element(nums , val):
    l = len(nums)
    print(l)
    for i in range(0, l-1):
        if nums[i] == val:
            nums.pop(i)
    return nums


nums = [1, 3, 3, 3, 4, 5]
val = 3
result = remove_element(nums, val)
print(result)