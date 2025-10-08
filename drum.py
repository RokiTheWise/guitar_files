from drumstring import DrumString
from stdaudio import play_sample
import stdkeys

# Map keys to (instrument_name, base_freq, decay)
DRUMS = {
    "a": ("kick", 50, 0.999999),
    "s": ("snare", 200, 0.99),
    "d": ("tom_low", 120, 0.996),
    "f": ("tom_mid", 180, 0.996),
    "g": ("tom_high", 300, 0.996),
    "h": ("hihat_closed", 50, 0.99),
    "j": ("hihat_open", 3000, 0.98),
    "k": ("crash", 2500, 0.985)
}

# Create drum objects
drums = {k: DrumString(freq, decay) for k, (_, freq, decay) in DRUMS.items()}

hitted = set()

stdkeys.create_window()
while True:
    stdkeys.poll()

    if stdkeys.has_next_key_typed():
        action, key = stdkeys.next_key_typed()
        if action == "press" and key in drums:
            drums[key].hit()
            hitted.add(drums[key])

    sample = 0
    inactive = []
    for d in hitted:
        if d.time() > 44100:   # 1 second cutoff (adjust per drum)
            inactive.append(d)
            continue
        sample += d.sample()
        d.tick()

    for d in inactive:
        hitted.remove(d)

    play_sample(max(-1.0, min(1.0, sample)))
