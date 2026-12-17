# Day 5: shell commands

## Counting and searching

grep -c ERROR day05/app.log
→ (what does this do?) --> -c   give  the  count which  exactly  matches  ERROR   grep  is  like  a  regex  for  terminal  or  server

grep -ci error day05/app.log
→ (why does this give a different number?)  -->  in this  we  get  the  count of  error  but this  time  we  get  both error and  ERROR  -i   is  case  insensitive 

grep -civ error day05/app.log
→ (what does -v change?) --> in this  we  addded -v which is  nothing  but  inverse  of  what  we  got  in  definition we  get  the  count  of non - error in a  line

grep /checkout day05/app.log
→ (what does this show?) --> this  gives  the  line  that  exact match of the  keyword  /checkout

wc -l day05/app.log
→ (what does this count?) -->  this gives  the  total no of  lines  present in the  app.log

tail -3 day05/app.log
→ (what does this show?) -->  just  prints  the last  3  lines  in  a  app.log

## The pipeline

tr -s ' ' < day05/app.log | cut -d' ' -f5 | sort | uniq -c | sort -rn    
→ tr -s ' ' does...   --> trim the  extra  empty spaces (squeeze)
    Do this --> "hello    world"  →  "hello world"     ← squeeze
    Not Do this --> "hello    world"  →  "helloworld"      ← what remove would do
→ cut -d' ' -f5 does...  --> cut  the  delimiter or split  by  the  empty space and  give the fifth word  of  the  line
→ sort does...  -->  sort  the  values  in  acesding  order
    sort      → 1, 10, 2, 3     ← alphabetical: "10" comes after "1"
    sort -n   → 1, 2, 3, 10     ← numeric
    sort -rn  ->  10,3,2,1
→ uniq -c does...  -->  just  look  for  the  uniq values in  adjacent  lines 
    uniq does  this - 
        /cart
        /checkout
        /home
        /login
        /products
        /profile

    uniq -c  give the  count  of the  occurance  of the  word   aswell
        1 /cart
        2 /checkout
        3 /home
        1 /login
        2 /products
        1 /profile
→ sort -rn does...  --> sort  the  values in the  descending order

## What went wrong first time

cut -d' ' -f4 gave blank lines because...  --> it is  because  of the uneven  space in the  line  that caused  the empty line issue