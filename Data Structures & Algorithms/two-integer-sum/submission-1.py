class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create an empty hash map to keep track of value and index visited
        map = {} #value: index
        #loop through the array and find the difference with each value in array
        for i, num in enumerate(nums):
            diff= target-num
            #check if difference is already in hash map
            if diff in map:
                #return the index of diff (from map) and the current index i
                return [map[diff], i]
            #no match yet -> store current value and its index
            map[num]=i
        return [] #if solution exist, return empty list
        
        
            
            

        