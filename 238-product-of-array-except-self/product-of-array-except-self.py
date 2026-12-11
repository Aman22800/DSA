class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [1] * n

        # Prefix pass
        p = 1
        for i in range(n):
            ans[i] = p
            p *= nums[i]

        print("After prefix:", ans)

        # Suffix pass
        s = 1
        for i in range(n-1, -1, -1):
            ans[i] *= s
            s *= nums[i]

        print("After suffix:", ans)

        return ans