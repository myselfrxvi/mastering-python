def reverse_in_place(nums: list[int]) -> None:
    start = 0
    end = len(nums) - 1
    while start < end:
        nums[start], nums[end] = nums[end], nums[start]
        start += 1
        end -= 1



if __name__ == "__main__":
    a = [1, 2, 3, 4, 5]
    reverse_in_place(a)
    assert a == [5, 4, 3, 2, 1]

    b = [10, 20, 30, 40]
    reverse_in_place(b)
    assert b == [40, 30, 20, 10]

    c = [7]
    reverse_in_place(c)
    assert c == [7]

    d: list[int] = []
    reverse_in_place(d)
    assert d == []

    print("ALL TESTS PASSED!")
