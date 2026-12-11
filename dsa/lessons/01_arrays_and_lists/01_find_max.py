def find_max(nums: list[int]) -> int:
    max_num = nums[0]
    for num in nums:
        if num > max_num:
            max_num = num
    return max_num


if __name__ == "__main__":
    assert find_max([3, 7, 2, 9, 4]) == 9
    assert find_max([10]) == 10
    assert find_max([-5, -2, -9, -1]) == -1
    assert find_max([4, 4, 4]) == 4
    print("ALL TESTS PASSED!")
