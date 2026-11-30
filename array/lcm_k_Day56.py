def subarrayLCM(self, nums: list[int], k: int) -> int:
        count=0
        for i in range(0,len(nums)):
            curr_lcm=1
            for j in range(i,len(nums)):
                curr_lcm=lcm(curr_lcm,nums[j])
                if curr_lcm==k:
                    count+=1
                if curr_lcm>k or k%curr_lcm!=0:
                    break
        return count      