nums=[n for n in range(1,1001)
      if ((n%7==0)and(n%9==0)and str(n)==str(n)[::-1])]
print(nums)