class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans = []
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i] == nums2[j]:
                    a = nums1[i]
                    b = nums2[j:]
                    for k in range(len(b)):
                        if b[k] > a:
                            ans.append(b[k])
                            break
                    else:
                        ans.append(-1) 
        return ans