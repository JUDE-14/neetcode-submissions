class Solution:
    def hasDuplicate(self,nums):
        seen=[]
        for num in nums:
            if num in seen:
                return True
            else:
                seen.append(num)
        return False
    nums=[1,2,3,3]
