class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        numEven = 0
        numOdd = 0
        Final = []
        for x in range(len(nums)):
            if nums[x] % 2 == 0:
                numEven += 1
            else:
                numOdd += 1
    
        print(numEven)
        print(numOdd)
        for k in range(numEven):
            Final.append(0)

        for k in range(numOdd):
            Final.append(1)

        return Final
            