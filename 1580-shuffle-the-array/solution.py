class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        mid = len(nums)//2
        first = nums[:mid]
        second = nums[mid:]
        result = []
        for i in range(n):
            result.append(first[i])
            result.append(second[i])
        return result

               
        