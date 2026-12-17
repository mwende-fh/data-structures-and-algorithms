OBJECTIVE
Develop  a program that computes factorials from 1! to n! using both a forward stack and a backward stack.

(a)ALGORITHMS

MODULE 1 : INPUT
1. Start
2. Ask the user to enter a non-negative integer n
3. Read n
4. If the input is not an integer, is negative. or is greater than 2o, display an error and stop.
Otherwise, pass n to the two factorial modules

MODULE 2 : FORWARD STACK
1. Create an empty stack
2. Push the integers from 1 up to n
3. while the stack is not empty:
     - Read the top element
     - Remove the top element
     - Set factorial = 1
     - Multiply factorial by every integer from 1 up to   the removed element and its factorial
     - Display the removed element and its factorial
4. Stop


(b)STACK AS A DATA STRUCTURE
     A stack is a linear data structure in which insertion and removal take place at one end called thw top. It followa the Last In, First Out (LIFO) principle: the last item added is the first item removed.

   BASIC OPERATIONS
    - Push: Adds an element to the top of the stack.
    - Pop: Removes the top element
    - Top/Peek: Views the top element without removing it
    - isEmpty: Checks whether the stack contains no elements
    - isFull: Checks whwther a fixed-capacity stack has reached its maximum size

   REAL-LIFE APPLICATIONS
   1. Undo and Redo: Applications keep track of actions so users can reverse or repeat them
   2. Browser navigation: A stack can help manage pages visisted during navigation
   3. Function Calls: Programs use a call stack to keep track of active function calls and where execution should return.
   4. Expression evaluation: Stacks are used when evaluating arithmetic expressions and converting expressions between forms
   5. Backtracking: Algorithms use stacks to return to earlier states when apath or choice does not work
   6. Physical Stacking: A pile of plates follows LIFO because the last plate placed on top is removed first


(c)C++ IMPLEMENTATION
The source code is in factorial_ stacks.cpp. It uses the C++ Standard Library stack container and implements both orders:
    -Forward stack: Pushes n down to 1, it calculates and displays factorials in ascending order
    -Backward stack: Pushes 1 up to n, it calculates and displays factorials in descending order.
The limit is n = 20 because larger factorials do not fit in unsigned lon long. Building either stack takes O(n) time and space.

