class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb_call = {} #initializing the dictionary
        frequency, result = [], []

        for each in bulbs: #we are going to deal with the frequency
            bulb_call[each] = bulb_call.get(each, 0)+1
        
        for key, val in bulb_call.items():
            if val%2 == 1:
                result.append(key)
                
        result.sort()
        return result


        