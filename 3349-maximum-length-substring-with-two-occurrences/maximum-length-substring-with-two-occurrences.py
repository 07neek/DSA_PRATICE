class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        sub_dict = {}
        slow = max_sub = 0
        for fast, char in enumerate(s):
            sub_dict[char] = sub_dict.get(char, 0) + 1
            while sub_dict[char] > 2:
                sub_dict[s[slow]] -= 1
                slow += 1
            max_sub = max(max_sub, fast - slow + 1)
        return max_sub