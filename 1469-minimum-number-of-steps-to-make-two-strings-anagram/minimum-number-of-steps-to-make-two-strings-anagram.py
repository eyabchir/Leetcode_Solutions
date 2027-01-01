class Solution(object):
    def minSteps(self, s, t):
       dictocc1 ={}
       dictocc2 ={}
       steps=0
       for c in s :
        if c not in dictocc1:
           dictocc1[c]=1
        else:
           dictocc1[c]+=1
       
       for c in t :
        if c not in dictocc2:
           dictocc2[c]=1
        else:
           dictocc2[c]+=1

       for key, value in dictocc1.items():
        if key not in dictocc2:
            steps+=value
        else :
            if value-dictocc2[key] >0 :
                steps+= value-dictocc2[key]

       return steps         


       
       return steps    


