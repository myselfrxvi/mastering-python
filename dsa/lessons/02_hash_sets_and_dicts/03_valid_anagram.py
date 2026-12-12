def is_anagram(s: str, t: str) -> bool:
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    
    for ch in t:
        if ch not in count or count[ch] == 0:
            return False
        count[ch] -= 1
    return True

if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("listen", "silent") is True
    assert is_anagram("a", "ab") is False
    assert is_anagram("", "") is True
    print("ALL TESTS PASSED!")
