import numpy as np
from scipy.io.wavfile import write
fs = 44100
duration = 3
t = np.linspace(0,duration,int(fs*duration),False)
f0 = 220
for N in [1,3,5,7,9,11]:
    x = np.zeros_like(t)
for k in range(1,N+1,2):
    x += (1/k) * np.sin(2 * np.pi * k * f0 * t)
x = x/np.max(np.abs(x))
write(f"square_{N}.wav",
fs,
(32767* x).astype(np.int16))