'''
Set only has unique numbers 

checks 

'''
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp= set() #set (unique elements)
        for i in nums:
            if i in temp:
                return True
            temp.add(i)
        return False