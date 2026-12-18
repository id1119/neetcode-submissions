
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        string =""
        for digit in digits:
            string += str(digit)
        out=int(string)
        out += 1
        string = str(out)
        output =[]
        for s in string:
            output.append(int(s))
        return output       