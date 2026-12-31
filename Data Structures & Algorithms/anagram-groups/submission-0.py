class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #create hash map
        result=defaultdict(list) #mapping charCount to list of anagrams
        #default hash map is list, in case count does not exist

        #iterate through all the string
        for s in strs:
            #count how many of each char it has
            count=[0]*26 # one for each char in alphabet(a-z)

            #go through each char in string and count how many of each char
            for c in s:
                #map index to char by taking ascii value of current char and subtract from ascii value lower case a
                count[ord(c)- ord("a")] +=1 #count how many char have by inc
                #ex: a = 80 (random ascii) so index would be 80-80=0 

        #add all string with specific count together,
            #change to tuple so its immutable
            result[tuple(count)].append(s)

        return list(result.values())



