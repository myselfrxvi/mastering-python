class Solution:
    def two_sum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            needed = target - num
            if needed in seen:
                return [seen[needed], i]
            seen[num] = i
        return False

if __name__ == "__main__":
    assert Solution().two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert Solution().two_sum([3, 2, 4], 6) == [1, 2]
    assert Solution().two_sum([3, 3], 6) == [0, 1]
    assert Solution().two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("ALL TESTS PASSED!")
