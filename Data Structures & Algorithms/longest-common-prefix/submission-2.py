class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        currentIndex = 0
        currentLongest = ""

        x = False
        while not x:
            for word in strs:
                if currentIndex >= (len(word)):
                    x = True
                    return currentLongest
            
            currentPosList = []
            for i in strs:
                currentPosList.append(i[currentIndex])
            if len(set(currentPosList)) == 1:
                currentLongest += currentPosList[0]
            else:
                x = True
                return currentLongest
            currentIndex += 1

            