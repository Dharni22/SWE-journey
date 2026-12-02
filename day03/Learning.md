### Four  stages  of  python
    1. Lexing and  parsing --> In  this  the code  first  separate  into small small  portions  then  check the  syntax is  correct  or  not .if not  
        then  the  code  will  throw the  syntax  error  without  going into the  further  step.

    2.Converting into Bytecode -->  In this  the  code will  be  complied  and  converted into  bytecode  once  the  syntax  is correct.The  byte  code
         is nothing but  the  code  that  machine  can  understand it  easily  but  it  is  not  the  low  level  machine  code  but  some what  near  to it.Also  this  code  is  stored in the  .pyc  for  future reuse  without  any changes.

    3.Running  in PVM  --> Once  the  bytecode  is  ready  the  bytecode  reads  by  the  PVM  then  it  execute  the code line  by line .

    4.Error tracking  and traceback -->  The  error tracking is  nothing but  you should understand  the  error  for that  you  should  not  deep dive 
        into  the error  logs  just  understand  what  error  it is  and it  will  be  present in the  last  line of  the  error  flag so  that  you  should read it  from the  bottom up  format  to  check  where it  occured.

    
#####  difference  between  syntax  error  and a runtime  error
    Syntax error: the  syntax  error  is  nothing  but  the  human  errors  that  occur  while  typing  the  code.it won't  run  becuase  the  program
        needs  the  proper  syntax  before  execution.
        eg:(/home/dharni.selvan/learn/swe-journey/.venv) dharni.selvan@DT-BLR-DHARNI:~/learn/swe-journey$ python day03/error.py
            File "/home/dharni.selvan/learn/swe-journey/day03/error.py", line 2
            print(i
                   ^
            SyntaxError: '(' was never closed

    Runtime  error: run  time  error  is  the  error  occuring  during  the execution of  the program like  value  error  or  Zero  division error  etc.
       eg: (/home/dharni.selvan/learn/swe-journey/.venv) dharni.selvan@DT-BLR-DHARNI:~/learn/swe-journey$ python day03/error.py
            5.0
            10.0
            Traceback (most recent call last):
            File "/home/dharni.selvan/learn/swe-journey/day03/error.py", line 2, in <module>
                result = 10 / (i - 3)
                         ~~~^~~~~~~~~
            ZeroDivisionError: division by zero
            (/home/dharni.selvan/learn/swe-journey/.venv) dharni.selvan@DT-BLR-DHARNI:~/learn/swe-journey$ 





