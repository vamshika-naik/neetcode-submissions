class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        if not arr:
            return arr
        l = len(arr)
        for i in range(0,l):
            arr[i] = max(arr[(i+1):], default=None)
        arr[-1] = -1
        return arr