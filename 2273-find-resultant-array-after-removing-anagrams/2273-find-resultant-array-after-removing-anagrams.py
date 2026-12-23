class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        stack = []
        final_stack = []

        for each_word in words:
            letter_count = [0] * 26
            for each_letter in each_word:
                letter_count[ord(each_letter) - ord('a')] += 1 
                 
            if not stack or stack[-1] != letter_count:
                stack.append(letter_count)
                final_stack.append(each_word)
        
        return final_stack
