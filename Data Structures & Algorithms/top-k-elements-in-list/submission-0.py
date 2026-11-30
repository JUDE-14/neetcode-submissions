class Solution:
    def topKFrequent(self, nums,k):
        count={}
        for num in nums:
            if num not in count:
                count[num]=0
            count[num]+=1
        sorted_num=sorted(count,key=lambda num:count[num],reverse=True)
        return sorted_num[:k]
    nums = [4, 4, 4, 5, 5, 6, 6, 6, 6]
    k = 2 

        