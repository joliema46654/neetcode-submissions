class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {} #to count occurences of each value
        #index is freq and value is gonna be a list of value that occur a number of time
        freq=[[] for i in range(len(nums)+1)]

        #go through every values in nums
        for n in nums:
            #count how many times this value occurs = add to the current count of n value, if n it does not exist default to 0
            count[n] = 1+count.get(n,0)

        #go through each value counted, count,item -> returns every key value pair in dict
        for n, c in count.items():
        #for this specific count, add value to the list (this value n, appears c num of time)
            freq[c].append(n)
        
        #result for top k elements,
        res=[]
        #iterate to get numbers that occur most frequently, in ascending order
        for i in range(len(freq)-1,0,-1): #start from last index and go down the array
            #for every value n in freq array at index i
            for n in freq[i]:
                res.append(n) #add n value that occur most fre
                #to determine when to stop, output is same size as k
                if len(res) == k:
                    return res

        