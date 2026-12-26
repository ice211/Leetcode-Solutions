class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb_call = {} #initializing the dictionary
        result = []

        for each in bulbs: #we are going to deal with the frequency
            bulb_call[each] = bulb_call.get(each, 0)+1
        
        for key, val in bulb_call.items():
            if val%2 == 1:
                result.append(key)

        #try this
        #for bulb in range(1, 101):
        #    if bulb_call.get(bulb, 0) % 2 == 1:
        #        result.append(bulb)

        result.sort()
        return result


        