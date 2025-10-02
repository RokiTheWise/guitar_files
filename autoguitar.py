from guitarstring import GuitarString
from stdaudio import play_sample
import stdkeys
import time

# a function that initializes the values of the keys to be plucked
def initialize():
    global CONCERT_LIST, Strings, octave_balance, octave_val, STANDARD_HZ, SEMITONE_RATIO
    CONCERT_LIST = []
    for i in range(0, 20):
        CONCERT_LIST.append(STANDARD_HZ * (SEMITONE_RATIO ** (i - octave_val)))
    Strings = []
    for i in CONCERT_LIST:
        Strings.append(GuitarString(i))
    print(f"you are in Octave: {octave_balance}")

if __name__ == '__main__':
    print("----- Welcome to Guitar Simulator -----")
    stdkeys.create_window()

    octave_balance = 0
    scale_rate = 12
    octave_val = 12
    STANDARD_HZ = 440
    SEMITONE_RATIO = 1.059463
    sustain = False
    initialize()

    keyboard = "q2we4r5ty7u8i9op-[=]"
    plucked_Strings = set()

    # track active keys for auto-strumming
    active_keys = {}  # key -> (string, last_pluck_time)

    strum_interval = 0.2  # seconds between strums (adjust!)

    n_iters = 0
    while True:
        if n_iters == 1000:
            stdkeys.poll()
            n_iters = 0
        n_iters += 1

        # check for key events
        if stdkeys.has_next_key_typed():
            action, key = stdkeys.next_key_typed()
            if key in keyboard and len(key) == 1:
                s = Strings[keyboard.index(key)]
                if action == "press":
                    s.pluck()
                    s.sethold()
                    plucked_Strings.add(s)
                    active_keys[key] = (s, time.time())  # track for auto-strum
                elif action == "release":
                    s.setreg()
                    if key in active_keys:
                        del active_keys[key]

            elif key == '.' and action == "press":
                octave_balance += 1
                octave_val -= scale_rate
                initialize()
            elif key == ',' and action == "press":
                octave_balance -= 1
                octave_val += scale_rate
                initialize()

        # auto-strum check
        now = time.time()
        for k, (s, last_time) in list(active_keys.items()):
            if now - last_time >= strum_interval:
                s.pluck()
                active_keys[k] = (s, now)  # update last strum time

        # audio mixing
        sample = 0
        inactive_strings = []
        for x in plucked_Strings:
            if x.showdecay() < 1 and x.time() > 220500:
                inactive_strings.append(x)
                continue
            sample += x.sample()
            x.tick()

        for x in inactive_strings:
            plucked_Strings.remove(x)

        sample = max(-1.0, min(1.0, sample))
        play_sample(sample)
