class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        for charS in s:
            if charS in seen:
                seen[charS] += 1;
            else:
                seen[charS] = 1;
        for charT in t:
            if charT in seen:
                seen[charT] -= 1;
            else:
                return False
        for total in seen:
            if seen[total] != 0:
                return False
        return True