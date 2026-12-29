class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        flag = 0
        for i in nums :
            if i in seen :
                flag +=1
            else:
                seen.add(i)
        if flag >= 1 :
            return True
        else :
            return False


        