class Solution:
    def countSeniors(self, details: List[str]) -> int:
        total = 0
        for senior in details:
            if int(senior[11:13]) > 60:
                total +=1 
        return total