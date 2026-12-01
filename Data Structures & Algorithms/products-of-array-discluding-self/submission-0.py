class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # left x right of number
        '''
        [0, 2, 4, 0, 9, 8]

        create a left hash table
        create a right hash table


        '''
        l = {}
        r = {}

        # First multiply everything from the left
        current_prod = 1
        for i in range(0, len(nums)):
            current_prod *= nums[i]
            l[i] = current_prod

        # Multiply everything from the right
        current_prod = 1
        for i in range(len(nums) - 1, -1, -1):
            current_prod *= nums[i]
            r[i] = current_prod
        
        all_answers = [0] * len(nums)
        for i in range(0, len(nums)):
            if i == 0:
                all_answers[i] = r[i + 1]
            elif i == len(nums) - 1:
                all_answers[i] = l[i - 1]
            else:
                all_answers[i] = r[i + 1] * l[i - 1]
        
        return all_answers