class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_dict, s_dict = {},{}
        s_len = len(s)
        t_len = len(t)

        if  s_len < t_len: return ''

        for each in t: t_dict[each] = t_dict.get(each, 0)+1 
         
        l,r= 0,0
        start_index = -1 
        min_window = float('inf')

        def valid():
            for key in t_dict:
                if key not in s_dict: return False
                elif s_dict[key] < t_dict[key]: return False
            return True
        
        for r in range(s_len): 
            s_dict[s[r]] = s_dict.get(s[r], 0)+1

            while valid():
                w = r - l + 1 
                if w < min_window:
                    start_index = l
                    min_window = w

                if s_dict[s[l]] == 0: del s_dict[s[l]]
                else: s_dict[s[l]] -= 1 
                l += 1

        if min_window == float('inf'): return ''
        else: return s[start_index: start_index + min_window]


            
            
