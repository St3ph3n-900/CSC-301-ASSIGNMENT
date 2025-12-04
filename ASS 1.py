# 1. 5 DIFFERENCES BETWEEN QUEUES AND STACKS
# A). Queues:  First to be in queue is the.  first to go out of the queue and vice versa (FIFO)
#     Stacks:   First to be in the stack is the last to go out and vice versa.
# B). Queues:  Both insertion (push) and removal (pop) happen at the same end (the top)
#     Stacks:  Insertion (enqueue) happens at the rear/back, removal (dequeue) happens at the front.
# C). Queues:  Only one end (the top) is accessible for both insertion and removal
#     Stacks:  Only the most recently accessed element can be accessed/removed next
# D). Queues:  Typical operations: push, pop, peek/top.
#     Stacks:  Enqueue, dequeue, front/peck
# E). Queues:  Accessing or removing the next element to be processed is O(1) (It's always the top). 
#     Stacks:  Accessing or removing the next element is also O(1) at the front but inserting at the rear
#     is O(1) only in efficient implementations clinked. (List or Circular array); naive array-based queues can require 
#     O(n) for enqueue or dequeue

# 2. FIND OUT THE TIME COMPLEXITY BETWEEN STACKS AND QUEUES.
# A. Operation : Push/Enqueue 
#    Stack(Array or Linked list) : O(1)
#    Queue(Efficient Implentation) : O(1)
#    Queue(Naive Array Implentation) : O(1) / O(n)
# B. Operation : Pop/Dequeue
#    Stack(Array or Linked list) : O(1)
#    Queue(Efficient Implentation) : O(1)
#    Queue(Naive Array Implentation) : O(n)
# C. Operation : Peek/Front 
#    Stack(Array or Linked list) : O(1)
#    Queue(Efficient Implentation) : O(1)
#    Queue(Naive Array Implentation) : O(1)
# D. Operation: Search Contains 
#    Stack(Array or Linked List) : O(n)
#    Queue(Efficient Implentation) : O(n)
#    Queue(Naive Array Implentation) : O(n)
# E. Operation : isEmpty/Size
#    Stack(Array or Linked list) : O(1)
#    Queue(Efficient Implentation) : O(1) 
#    Queue(Naive Array Implentation) : O(1) 