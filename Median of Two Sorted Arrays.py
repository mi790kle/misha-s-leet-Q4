import random
nums1 = []
nums2 = []
for _ in range(random.randint(5,10)):
    nums1.append(random.randint(0,100))
for _ in range(random.randint(5, 10)):
    nums2.append(random.randint(0,100))
nums1.extend(nums2)
nums1.sort()
print(len(nums1))
print(nums1)
if len(nums1) % 2 == 0:
    answer = (nums1[len(nums1)//2] + nums1[len(nums1)//2-1])/2
else:
    answer = nums1[len(nums1)//2]
print(answer)