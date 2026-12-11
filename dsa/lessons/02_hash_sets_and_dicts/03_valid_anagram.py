def is_anagram(s: str, t: str) -> bool:
    """Return True if t is an anagram of s (same characters and counts), else False."""
    raise NotImplementedError("Replace this line with your solution")


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("listen", "silent") is True
    assert is_anagram("a", "ab") is False
    assert is_anagram("", "") is True
    print("ALL TESTS PASSED!")
