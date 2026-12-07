class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        pre, total_pre = [], 1

        for i in range(len(nums)):
            total_pre *= nums[i]
            pre.append(total_pre)
  
        n = len(nums)
        post, total_pro = [0] * n, 1
        for i in range(n - 1, -1, -1): 
            total_pro *= nums[i]
            post[i] = total_pro
        
        res = [0] * n
        for i in range(n): 

            if i == 0:
                res[0] = post[i + 1]
            elif i == n - 1: 
                res[n - 1] = pre[i - 1]
            else:
                res[i] = pre[i - 1] * post[i + 1]
        return res  



        

        


