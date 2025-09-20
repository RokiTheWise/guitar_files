#!/usr/bin/env python3

class RingBuffer:
    def __init__(self, capacity: int):
        '''
        Create an empty ring buffer, with given max capacity
        '''
        # TO-DO: implement this
        self.MAX_CAP = capacity
        self._front = -1
        self._rear =  0
        self.buffer = [None] * capacity

    def size(self) -> int:
        '''
        Return number of items currently in the buffer
        '''
        # TO-DO: implement this
        if self._front == -1:
            return 0
        elif self._rear > self._front:
            return self._rear - self._front
        else:
            return self.MAX_CAP - (self._front - self._rear)

    def is_empty(self) -> bool:
        '''
        Is the buffer empty (size equals zero)?
        '''
        # TO-DO: implement this
        return self.size() == 0
        
    def is_full(self) -> bool:
        '''
        Is the buffer full (size equals capacity)?
        '''
        # TO-DO: implement this
        return self.size() == self.MAX_CAP

    def enqueue(self, x: float):
        '''
        Add item `x` to the end
        '''
        # TO-DO: implement this
        if self.is_full():
            raise RingBufferFull
        else:
            if self._front == -1:
               self._front = 0
            self.buffer[self._rear] = x
            if self._rear != self.MAX_CAP - 1:
                self._rear = self._rear + 1
            else:
                self._rear = 0

    def dequeue(self) -> float:
        '''
        Return and remove item from the front
        '''
        # TO-DO: implement this
        if self.is_empty():
            raise RingBufferEmpty
        else:
            value = self.buffer[self._front]
            self.buffer[self._front] = None
            if self._front != self.MAX_CAP - 1:
                self._front = self._front + 1
            else:
                self._front = 0

            if self._front == self._rear and self.buffer[self._front] is None:
                self._front = -1
                self._rear = 0
            return value
            
    def peek(self) -> float:
        '''
        Return (but do not delete) item from the front
        '''
        # TO-DO: implement this
        if self.is_empty():
            raise RingBufferEmpty
        else:
            return self.buffer[self._front] 


class RingBufferFull(Exception):
    '''
    The exception raised when the ring buffer is full when attempting to
    enqueue.
    '''
    pass

class RingBufferEmpty(Exception):
    '''
    The exception raised when the ring buffer is empty when attempting to
    dequeue or peek.
    '''
    pass
