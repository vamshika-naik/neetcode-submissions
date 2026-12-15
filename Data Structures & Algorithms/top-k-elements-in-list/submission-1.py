class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k == 0: 
            return []
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        sort_freq = sorted(freq.items(), key=lambda item: item[1], reverse=True)
        res = []
        for i, j in sort_freq[:k]:
            res.append(i)
        return res