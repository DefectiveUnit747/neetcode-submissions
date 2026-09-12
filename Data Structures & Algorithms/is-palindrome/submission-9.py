class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        s1 = []
        for i in s:
            if i.isalnum():
                s1.append(i.lower())

        l = len(s1)
        mp = l // 2
        i = 0

        while i < mp:
            first = s1[i]
            second = s1[l - (i + 1)]
            if first != second:
                return False
            i += 1
        
        return True
