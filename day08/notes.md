there  are  two  things in python mutable and immutable 
  mutable - list ,dict,set
  immmutable - int,str,tuple,boolean

  in python  we  assign a  value to  a  variable  
  eg:
   a = 10 
   b = a 
   print (b) #10
   b= b + 10 
   print (a,b) #(10,20)
because the  first  10  was  stored in one  place and b used the  same place  for reference and  the value is mutable (int)  so  there is  no default method change the  value in same  place  so  it  created a  new place to save  the  variable with the new value

in some  cases :
   a = [10,11] 
   b = a 
   print (b) #[10,11]
   b.append(10)
   print (a,b) #[10,11,10]  [10,11,10]

other cases:
 a=[10,11]
 b=a[:]
 b.append(12)
 print(a,b)[10,11][10,11,12]

[[0]*3] * 3  PRINTS as [[0,0,0],[0,0,0],[0,0,0]] but all three rows are
the SAME list. grid[0][0] = 1 changes all three.
Use [[0]*3 for _ in range(3)] instead — the comprehension runs three
times and builds three separate lists.

The inner [0]*3 is fine: it also shares references, but to the integer 0,
which is immutable. Assigning to a slot rebinds that slot only.


b.append(12)  returns nothing  it  just done the  job for  value call b .
there  is  a inifinte list aswell a=[10,11]  b=a  b.append(a)  gives [10,11,[......]]

append() returns None. It mutates the list and hands back nothing.
So NEVER write b = b.append(12) — that appends, then sets b to None.
Just write b.append(12).

Same for sort(), reverse(), extend(), set.add(), dict.update().
Compare: nums.sort() mutates and returns None, sorted(nums) returns a new list.