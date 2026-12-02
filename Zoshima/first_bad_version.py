def firstBadVersion(n, b):
   low = 1
   high = n

   while low < high:
     mid = (low + high) //2
     if mid >= b:
       high = mid 
     else:
      low = mid + 1
   return low