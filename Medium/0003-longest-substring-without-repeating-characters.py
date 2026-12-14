lass Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}

        left = 0
        right = 0
        tot = 0
        for i, char in enumerate(s):
          if char in seen:
            left = max(left, seen[char] + 1)
          seen[char] = i
          err = i - left + 1
          if tot < err:
            tot = err
        return tot