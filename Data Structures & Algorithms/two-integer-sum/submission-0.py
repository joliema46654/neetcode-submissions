class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create an empty hash map to keep track of value and index visited
        map = {}
        #loop through the array and find the difference with each value in array
        for i, num in enumerate(nums):
            diff= target-num
            #if difference value is in hash map, return the value and the index of diff values
            if diff in map:
                return [map[diff], i]
            map[num]=i
        return [] #if diff value does not exist in hash map, leave blank
        
        
            
            

        