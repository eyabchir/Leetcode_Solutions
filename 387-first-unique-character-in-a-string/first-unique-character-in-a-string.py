class Solution(object):
    def firstUniqChar(self, s):
        D={}
        for i in s:
            if i not in D :
                D[i]= 1
            else :
                D[i]+=1

        for ind ,letter in enumerate(s):
            if D[letter] == 1:
                return ind
        
        return -1    




        