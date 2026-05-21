# Guitar Simulator

A real-time keyboard-driven instrument simulator built in Python. Play guitar strings and drums using your keyboard, with physically modeled sound synthesis via the Karplus-Strong algorithm.

## Features

- **Guitar** — pluck individual strings mapped to keyboard keys across a 20-note range
- **Sustain** — hold a key to sustain a note; release to let it decay naturally
- **Octave shifting** — shift up or down octaves on the fly
- **Auto-strum** — hold a key and it re-plucks automatically at a set interval
- **Drums** — eight drum voices (kick, snare, toms, hi-hat, crash) on a separate keyboard layout
- **Scale playback** — non-interactive demo that plays up and down a chromatic scale

## How It Works

Sound is synthesized using the **Karplus-Strong algorithm**:

1. A ring buffer is filled with white noise when a string is plucked/drum is hit.
2. On each tick, the front sample is removed, averaged with the next sample, multiplied by a decay factor, and re-enqueued.
3. For drums, the averaged value is randomly negated before re-enqueuing to produce a noisier, percussive timbre.
4. Samples are streamed to audio output at 44,100 Hz via pygame.

## Requirements

- Python 3.10+
- pygame
- numpy

```
pip install -r requirements.txt
```

## Running

### Guitar (manual pluck)
```
python guitar.py
```

### Guitar (auto-strum while held)
```
python autoguitar.py
```

### Drums
```
python drum.py
```

### Scale demo
```
python scale.py
```

## Keyboard Layout

### Guitar (`guitar.py` / `autoguitar.py`)

```
Key:   q  2  w  e  4  r  5  t  y  7  u  8  i  9  o  p  -  [  =  ]
Note:  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20
```

| Key | Action |
|-----|--------|
| `,` | Shift octave down |
| `.` | Shift octave up |

The base pitch is A4 (440 Hz). Each key maps to a semitone using the ratio 2^(1/12) ≈ 1.059463.

### Drums (`drum.py`)

| Key | Voice |
|-----|-------|
| `a` | Kick |
| `s` | Snare |
| `d` | Tom (low) |
| `f` | Tom (mid) |
| `g` | Tom (high) |
| `h` | Hi-hat (closed) |
| `j` | Hi-hat (open) |
| `k` | Crash |

## Project Structure

| File | Description |
|------|-------------|
| `guitar.py` | Main guitar simulator |
| `autoguitar.py` | Guitar simulator with auto-strum |
| `drum.py` | Drum kit simulator |
| `scale.py` | Non-interactive chromatic scale demo |
| `guitarlite.py` | Minimal two-string demo (A and C) |
| `guitarstring.py` | `GuitarString` class — Karplus-Strong for pitched strings |
| `drumstring.py` | `DrumString` class — Karplus-Strong variant for drums |
| `ringbuffer.py` | Fixed-capacity circular buffer used by both string classes |
| `stdaudio.py` | Audio output via pygame |
| `stdkeys.py` | Keyboard input via pygame |
