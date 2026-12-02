class Solution:
    def countSeniors(self, details: List[str]) -> int:
        if not details: 
            return 0
        count = 0
        for i in range(0,len(details)):
            age = int(str(details[i])[11:13])
            if (age > 60):
                count += 1
        return count