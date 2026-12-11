class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        row1 = "qwertyuiop"
        row2 = "asdfghjkl"
        row3 = "zxcvbnm"
        output = []

        for each in words:
            check = set()
            for letter in each:
                if letter.lower() in row1:
                    check.add(1)
                elif letter.lower() in row2:
                    check.add(2)
                else:
                    check.add(3)
        
            if len(check) == 1:
                output.append(each)
        return output
