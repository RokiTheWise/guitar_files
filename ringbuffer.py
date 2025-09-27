#!/usr/bin/env python3

class RingBuffer:
    def __init__(self, capacity: int):
        '''
        Create an empty ring buffer, with given max capacity
        '''

        self.MAX_CAP = capacity
        self._front = 0
        self._rear = 0
        self.buffer = [None] * capacity
        self._count = 0  # Explicitly track the number of items in the buffer

    def size(self) -> int:
        
        return self._count

    def is_empty(self) -> bool:
        '''
        Is the buffer empty (size equals zero)?
        '''

        return self._count == 0
        
    def is_full(self) -> bool:
        '''
        Is the buffer full (size equals capacity)?
        '''

        return self._count == self.MAX_CAP

    def enqueue(self, x: float):
        '''
        Add item `x` to the end
        '''

        if self.is_full():
            raise RingBufferFull
        
        self.buffer[self._rear] = x
        self._rear = (self._rear + 1) % self.MAX_CAP #sets back to 0 if rear has reached the end of the buffer
        self._count += 1

        

    def dequeue(self) -> float:
        '''
        Return and remove item from the front
        '''

        if self.is_empty():
            raise RingBufferEmpty
        
        value = self.buffer[self._front]
        self.buffer[self._front] = None
        self._front = (self._front + 1) % self.MAX_CAP #sets back to 0 if front has reached the end of the buffer
        self._count -= 1
        return value
            
            
    def peek(self) -> float:
        '''
        Return (but do not delete) item from the front
        '''

        if self.is_empty():
            raise RingBufferEmpty
        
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
