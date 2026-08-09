class solution:
    def jump(self,nums0):
        jumps=0
        ce=0
        farthest=0
        for i in range(len(nums0)-1):
            farthest=max(farthest,i+nums0[i])
            if i==ce:
                jumps+=1
                ce=farthest
        return jumps