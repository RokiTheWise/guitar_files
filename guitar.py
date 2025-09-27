from guitarstring import GuitarString
from stdaudio import play_sample
import stdkeys

if __name__ == '__main__':
    # initialize window
    stdkeys.create_window()
    CONCERT_LIST = []
    for i in range (0,20):
        CONCERT_LIST.append(440 * 1.059463**(i-12))
    
    Strings = []
    for i in CONCERT_LIST:
        Strings.append(GuitarString(i))

    keyboard = "q2we4r5ty7u8i9op-[=]"
    plucked_Strings = set()
    
    print("----- Welcome to Guitar Simulator -----")

    #done
    n_iters = 0
    while True:
        if n_iters == 1000:
            stdkeys.poll()
            n_iters = 0
        n_iters += 1

        if stdkeys.has_next_key_typed():
            key = stdkeys.next_key_typed().lower() 
            if key in keyboard and len(key) == 1:
                Strings[keyboard.index(key)].pluck()
                plucked_Strings.add(Strings[keyboard.index(key)])

        sample = 0
        inactive_strings = []
        for x in plucked_Strings:
            if x.time() > 220500:
                inactive_strings.append(x)
                continue
            sample += x.sample()              
            x.tick()

        for x in inactive_strings:
            plucked_Strings.remove(x)
            
        sample = max(-1.0, min(1.0, sample))
        play_sample(sample)



        #220,500 Decay Time after which remove from the set
        #set of all plucked strings
        #we can get the time which dictates the number of time that the tick has been called.

