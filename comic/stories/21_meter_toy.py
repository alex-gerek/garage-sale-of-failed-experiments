"""The meter that loved noise, as a toy. Story 21 of the Garage Sale of Failed Experiments.

  python 21_meter_toy.py        needs numpy, runs for a few seconds

This is not the program of Snip. It was written for the story, with its own settings,
and shows the same kind of mistake: the meter looks where the voice should be,
and its own steps alone can give a high score.
"""
import numpy as np

RATE, SIZE, HOP = 16000, 1024, 160           # samples per second, samples per look, samples between looks
SECONDS, TONES, LOOKS = 6, 20, 25            # length, tones of the voice, looks per score (a quarter of a second)
FRAMES = (SECONDS * RATE - SIZE) // HOP
WIDTH = RATE / SIZE                          # one channel is 15.6 hertz wide


def pitch(t, cents):
    """The voice we follow: 200 hertz, moving up and down five times per second."""
    return 200 * 2 ** (cents / 1200 * np.sin(2 * np.pi * 5 * t))


def meter(sound, cents, silent=False, upto=TONES):
    """Middle score over all tones and moments: 1 = moves exactly with the voice, 0 = no connection."""
    look = np.arange(FRAMES + 1)[:, None] * HOP + np.arange(SIZE)
    phase = np.angle(np.fft.rfft(sound[look] * np.hanning(SIZE), axis=1))
    track = pitch((np.arange(1, FRAMES + 1) * HOP + SIZE / 2) / RATE, cents)
    scores = []
    for tone in range(1, upto + 1):
        channel = np.rint(tone * track / WIDTH).astype(int)         # look where the voice should be
        n = np.arange(1, FRAMES + 1)
        turn = phase[n, channel] - phase[n - 1, channel] - 2 * np.pi * channel * HOP / SIZE
        turn = (turn + np.pi) % (2 * np.pi) - np.pi
        heard = channel * WIDTH + turn * RATE / (2 * np.pi * HOP)   # the frequency heard there
        if silent:
            heard = channel * WIDTH                                 # do not listen at all
        for i in range(0, FRAMES - LOOKS, 5):
            a, b = heard[i:i + LOOKS], track[i:i + LOOKS]
            scores.append(np.corrcoef(a, b)[0, 1] if a.std() > 0 else 0)
    return float(np.median(scores))


def tones(f):
    """A sound with TONES tones above each other; f is its pitch at every sample."""
    turn = 2 * np.pi * np.cumsum(f) / RATE
    return sum(np.sin(k * turn) / k for k in range(1, TONES + 1))


if __name__ == "__main__":
    t = np.arange(SECONDS * RATE) / RATE
    for cents in (25, 50, 100):
        noise = [meter(np.random.default_rng(seed).standard_normal(len(t)), cents) for seed in range(5)]
        few = np.random.default_rng(9).standard_normal(len(t)) * 1e-3
        still = tones(np.full(len(t), 200.0)) + few
        print(f"voice moves by {cents} cents:  the voice itself {meter(tones(pitch(t, cents)), cents):.2f}"
              f"   a still sound {meter(still, cents):.2f}, scoring only its 5 lowest tones {meter(still, cents, upto=5):.2f}"
              f"   white noise {min(noise):.2f} to {max(noise):.2f}"
              f"   not listening {meter(few, cents, silent=True):.2f}")
