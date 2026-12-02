########################################A
# Mark Deegan
# and Microsoft CoPilot
# 24th November 2023 17:39  
# Sine plus harmonics generation script
########################################
# import the required libraries
import numpy as np
from scipy.io.wavfile import write

# Parameters
fs = 44100          # Sample rate (Hz)
duration = 3.0      # Duration (seconds)
f0 = 440            # Fundamental frequency (Hz)

# Time vector
# Calculate how many samples are needed
t = np.linspace(0, duration, int(fs * duration), False)

# Harmonic sets to generate
# Each set contains the harmonic numbers to include in the waveform
# 1 = fundamental only
# 3 = third harmonic, 5 = fifth harmonic, etc.
harmonic_sets = [
    [1],
    [1, 3],
    [1, 3, 5],
    [1, 3, 5, 7],
    [1, 3, 5, 7, 9],
    [1, 3, 5, 7, 9, 11]
]
# end harmonic sets definition

# Corresponding filenames
# matching the harmonic sets defined above
filenames = [
    "01_sine.wav",
    "02_sine_h3.wav",
    "03_sine_h3_h5.wav",
    "04_sine_h3_h5_h7.wav",
    "05_sine_h3_h5_h7_h9.wav",
    "06_sine_h3_h5_h7_h9_h11.wav"
]
# end filenames definition

# Generate each file
# Loop over each harmonic set and corresponding filename
for harmonics, filename in zip(harmonic_sets, filenames):

    x = np.zeros_like(t)

    for k in harmonics:
        # Add the k-th harmonic to the waveform
        # initially, just add the harmonic scaled by 1/k, 1/1
        # then, as we move through the harmonics, we continue adding them scaled by 1/k
        # 1/3, 1/5 etc.
        x += (1 / k) * np.sin(2 * np.pi * k * f0 * t)

    # Normalize
    # Ensure the waveform is within [-1, 1] range before converting to PCM
    x = x / np.max(np.abs(x))

    # Convert to 16-bit PCM
    # Scale to 16-bit PCM range
    audio = (32767 * x).astype(np.int16)

    # Save file
    # Write the audio data to the file
    write(filename, fs, audio)

    # Inform the user that the file has been created
    print(f"Created {filename}")

# Inform the user that all files have been created
print("Done.")

########################################
# End of sine plus harmonics generation script  