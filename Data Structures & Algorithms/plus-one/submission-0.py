class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # Reverse the array

        new_digits = digits[:]

        print(new_digits)

        carry_over = 0
        for i in range(len(new_digits) - 1, -1, -1):
            if i == len(new_digits) - 1:
                if new_digits[i] == 9:
                    carry_over = 1
                new_digits[i] = (new_digits[i] + 1) % 10
            else:
                new_total = new_digits[i] + carry_over
                new_digits[i] = new_total % 10
                carry_over = new_total // 10 # Floor division to get carry over
        
        if carry_over > 0:
            return [carry_over] + new_digits


        return new_digits