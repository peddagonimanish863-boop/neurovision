import numpy as np
from scipy import signal
from typing import Dict, List
from app.core.config import settings

class EEGSignalProcessor:
    def __init__(self, fs: int = 250, n_channels: int = 8):
        self.fs = fs
        self.n_channels = n_channels
        self._setup_filters()
    
    def _setup_filters(self):
        """Setup bandpass and notch filters"""
        # Bandpass filter: 0.5-50 Hz
        self.sos_bandpass = signal.butter(
            4, [0.5, 50], btype='bandpass', fs=self.fs, output='sos'
        )
        
        # Notch filter: 60 Hz (power line interference)
        self.b_notch, self.a_notch = signal.iirnotch(60, 30, self.fs)
    
    async def process_chunk(self, eeg_chunk: np.ndarray) -> Dict:
        """
        Process a chunk of EEG data
        
        Args:
            eeg_chunk: (n_channels, n_samples) numpy array
            
        Returns:
            Processed data with features
        """
        # Apply bandpass filter
        filtered = signal.sosfilt(self.sos_bandpass, eeg_chunk, axis=1)
        
        # Apply notch filter
        filtered = signal.filtfilt(self.b_notch, self.a_notch, filtered, axis=1)
        
        # Extract features
        features = self._extract_features(filtered)
        
        # Calculate quality metrics
        quality = self._assess_quality(filtered)
        
        return {
            "filtered_data": filtered.tolist(),
            "features": features,
            "quality_score": quality
        }
    
    def _extract_features(self, eeg_data: np.ndarray) -> Dict:
        """Extract frequency domain features"""
        features = {}
        
        for ch in range(min(self.n_channels, eeg_data.shape[0])):
            freqs, psd = signal.welch(eeg_data[ch], fs=self.fs, nperseg=self.fs*2)
            
            # Extract band powers
            bands = {
                'delta': (0.5, 4),
                'theta': (4, 8),
                'alpha': (8, 13),
                'beta': (13, 30),
                'gamma': (30, 50)
            }
            
            band_powers = {}
            for band_name, (low, high) in bands.items():
                idx = np.logical_and(freqs >= low, freqs <= high)
                power = np.trapz(psd[idx], freqs[idx])
                band_powers[band_name] = float(power)
            
            features[f'ch{ch+1}'] = band_powers
        
        return features
    
    def _assess_quality(self, eeg_data: np.ndarray) -> float:
        """Assess signal quality (0-1 score)"""
        # Check for flat lines
        std_devs = np.std(eeg_data, axis=1)
        if np.any(std_devs < 0.1):
            return 0.0
        
        # Check for extreme values (artifacts)
        if np.any(np.abs(eeg_data) > 200):  # > 200 µV
            return 0.5
        
        # Check signal-to-noise ratio
        signal_power = np.mean(np.var(eeg_data, axis=1))
        if signal_power < 1.0:
            return 0.3
        
        return min(0.95, signal_power / 100)  # Normalize to 0-0.95 range

# Global processor instance
processor = EEGSignalProcessor()

async def process_eeg_stream(eeg_chunk: List[List[float]], user_id: str) -> Dict:
    """Process incoming EEG stream"""
    eeg_array = np.array(eeg_chunk)
    
    # Validate shape
    if eeg_array.shape[0] != settings.EEG_CHANNELS:
        raise ValueError(f"Expected {settings.EEG_CHANNELS} channels, got {eeg_array.shape[0]}")
    
    # Process signal
    result = await processor.process_chunk(eeg_array)
    
    return result
