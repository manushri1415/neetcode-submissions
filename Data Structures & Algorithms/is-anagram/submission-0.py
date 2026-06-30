'''
Understand:
    given 2 strings, s and t 
    return boolean
Anagram: contains exact characters as another string (no order needed)

Main idea:
    iterate loop, dict 
    count letter and frequencies and if two dict have same words and value/freq

Plan:
    create a empty dict var "dict1"
    create a empty dict var "dict2"
    for loop for s and use .get() to add the freq/value to a 
        key(alphabet in the string)
    for loop for t and use .get() to add the freq/value to a 
        key(alphabet in the string)
    if dict1 is equal to dict2 then return true else false.
'''
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1 = {}
        dict2 = {}
        for i in s:
            dict1[i] = dict1.get(i,0) + 1
        for j in t:
            dict2[j] = dict2.get(j,0) + 1
        if dict1 == dict2:
            return True
        return False