class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # [a:1 b:1]  [e:   i:   d:   b:1   a:1   o:  ]
        #  0  1  2  3  4  5   6  7
        #[ e  i  d  b  a  o   o  o]
        #           l
        #               r

        s1count_dict, s2window_dict ={}, {}
        if len(s2) < len(s1):
            return False 
            
        for each in s1:
            s1count_dict[each] = s1count_dict.get(each,0)+1
        
        l,r = 0,0

        while r < len(s2): 
    
            while r - l + 1 <= len(s1):
                s2window_dict[s2[r]] = s2window_dict.get(s2[r],0)+1
                r += 1

            if s1count_dict ==  s2window_dict:
                return True
            
            s2window_dict[s2[l]] -= 1

            if s2window_dict[s2[l]] == 0:
                del s2window_dict[s2[l]]

            l += 1
        return False 

            






            


