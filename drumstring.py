#!/usr/bin/env python3

import random
import math
from ringbuffer import RingBuffer

class DrumString:
    def __init__(self, frequency: float, decay: float):
        '''
        Create a guitar string of the given frequency, using a sampling rate of 44100 Hz
        '''
        # compute the max capacity of the ringx buffer based on the frequency
        # N = sampling rate / frequency, rounded up to nearest integer
        sampling_rate = 44100
        self.capacity = math.ceil(sampling_rate / frequency)
        # construct the ring buffer object and initialize with N zeros
        self.buffer = RingBuffer(self.capacity)
        for _ in range(self.capacity):
            self.buffer.enqueue(0.0)
        # initialize tick counter
        self._time = 0
        self.decay = decay

    @classmethod
    def make_from_array(cls, init: list[int]):
        '''
        Create a guitar string whose size and initial values are given by the array `init`
        '''
        # create GuitarString object with placeholder freq
        stg = cls(1000) 

        '''
        this can still be replaced by another line since the current method just throws away the 1000 right after.
        instead we can stg = object.__new__(cls)
        but we use the cls(1000) since it's given in the specs (we delete this comment when we are finalizing)
        '''
      
        stg.capacity = len(init)
        stg.buffer = RingBuffer(stg.capacity)
        for x in init:
            stg.buffer.enqueue(x)
        return stg

      

    def hit(self):
        '''
        Set the buffer to white noise, these are just some random noise that happens when you initially hit a drum
        '''
        self._time = 0
        # First, empty the buffer by dequeuing all items (by setting empty buffer)
        self.buffer = RingBuffer(self.capacity)
        # Then fill it with random noise
        for _ in range(self.capacity):
            noise = random.uniform(-0.5, 0.5)
            self.buffer.enqueue(noise)

    def tick(self):
        '''
        Advance the simulation one time step by applying the Karplus-Strong algo but a version for drums
        '''
        # Apply Karplus-Strong algorithm:
        # 1. Delete the sample at the front of the ring buffer
        first_sample = self.buffer.dequeue()
        
        # 2. Get the new first sample (which was the second sample)
        second_sample = self.buffer.peek()
            
        # 3. average the first two samples
        average = (first_sample + second_sample) / 2.0

        # 4. Randomly negate the average to simulate drum sound, then multiply by decay factor
        if random.random() < 0.5:
            average = -average

        # 5. multiply the value by the energy decay factor and add it to the end
        new_sample = average * self.decay  # energy decay factor
        self.buffer.enqueue(new_sample)
        
        # Increment time counter
        self._time += 1

    def sample(self) -> float:
        '''
        Return the current sample
        '''
        # Return the value at the front of the ring buffer
        return self.buffer.peek()

    def time(self) -> int:
        '''
        Return the number of ticks so far
        '''
        # Return the number of times tick() was called
        return self._time