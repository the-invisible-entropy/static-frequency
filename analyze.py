#!/usr/bin/env python3
"""
Analyze signal.wav and display its spectrogram.
The hidden message will be visible in the frequency domain.

Fragment 02:

"The voices started as whispers in the static. Random noise, I told myself. 
Pareidolia. The human brain finding patterns where none exist. But the 
whispers became words. The words became sentences. And I realized: the static 
was never random. It was a carrier wave. Someone has been broadcasting through 
the noise all along."

Next: See vault-of-shadows repository (layer2.zip password: frequency)

⧖
"""

import wave
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal as scipy_signal

def analyze_audio(filename="signal.wav"):
    """Analyze audio file and display spectrogram."""
    print("⧖ Analyzing audio file...")
    print()
    
    try:
        # Read WAV file
        with wave.open(filename, 'r') as wav_file:
            # Get audio parameters
            sample_rate = wav_file.getframerate()
            n_frames = wav_file.getnframes()
            duration = n_frames / sample_rate
            
            print(f"File: {filename}")
            print(f"Sample rate: {sample_rate}Hz")
            print(f"Duration: {duration:.2f}s")
            print(f"Frames: {n_frames}")
            print()
            
            # Read audio data
            audio_data = wav_file.readframes(n_frames)
            audio_array = np.frombuffer(audio_data, dtype=np.int16)
        
        # Create spectrogram
        frequencies, times, spectrogram = scipy_signal.spectrogram(
            audio_array,
            fs=sample_rate,
            nperseg=1024
        )
        
        # Plot spectrogram
        plt.figure(figsize=(12, 6))
        plt.pcolormesh(times, frequencies, 10 * np.log10(spectrogram), shading='gouraud')
        plt.ylabel('Frequency (Hz)')
        plt.xlabel('Time (s)')
        plt.title('Static Frequency - Spectrogram Analysis')
        plt.ylim([0, 8000])  # Focus on relevant frequency range
        plt.colorbar(label='Power (dB)')
        
        print("⧖ Displaying spectrogram...")
        print("Look carefully at the frequency patterns.")
        print("The message is hidden in plain sight.")
        print()
        print("⧖")
        
        plt.tight_layout()
        plt.show()
        
    except FileNotFoundError:
        print(f"✗ Error: {filename} not found")
        print("Run generate_signal.py first to create the audio file.")
        print("⧖")
    except Exception as e:
        print(f"✗ Error: {e}")
        print("Make sure you have the required dependencies:")
        print("  pip install numpy scipy matplotlib")
        print("⧖")

if __name__ == "__main__":
    analyze_audio()
