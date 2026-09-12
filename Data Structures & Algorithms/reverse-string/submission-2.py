class Solution:
    def reverseString(self, s: List[str]) -> None:
        l = len(s)
        mp = l // 2
        i = 0
        while i < mp:
            current = s[i]
            s[i] = s[l - (i + 1)]
            s[l - (i + 1)] = current

            i += 1
        
        return s

