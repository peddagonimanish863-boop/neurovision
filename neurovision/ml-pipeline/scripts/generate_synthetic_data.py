import numpy as np
from scipy import signal
from typing import List, Dict
import json
from pathlib import Path
from datetime import datetime

class SyntheticEEGGenerator:
    def __init__(self, fs: int = 250, n_channels: int = 8):
        self.fs = fs
        self.n_channels = n_channels
        
        # Intent-specific neural patterns
        self.intent_patterns = {
            'rest': {'freq': 10, 'amplitude': 5, 'channels': [0, 1, 2, 3, 4, 5, 6, 7]},
            'call': {'freq': 20, 'amplitude': 8, 'channels': [0, 1]},
            'navigate': {'freq': 15, 'amplitude': 7, 'channels': [4, 5]},
            'translate': {'freq': 18, 'amplitude': 6, 'channels': [2, 3]},
            'search': {'freq': 22, 'amplitude': 7, 'channels': [0, 1, 2, 3]},
            'dismiss': {'freq': 12, 'amplitude': 5, 'channels': [4, 5, 6, 7]},
        }
    
    def generate_trial(self, intent: str, duration: float = 1.0) -> np.ndarray:
        """Generate a single trial of EEG data for given intent"""
        n_samples = int(duration * self.fs)
        eeg = np.zeros((self.n_channels, n_samples))
        
        # Base noise
        for ch in range(self.n_channels):
            eeg[ch] = np.random.randn(n_samples) * 5
        
        # Add intent-specific pattern
        if intent in self.intent_patterns:
            pattern = self.intent_patterns[intent]
            t = np.arange(n_samples) / self.fs
            
            # Generate sinusoidal pattern
            intent_signal = pattern['amplitude'] * np.sin(2 * np.pi * pattern['freq'] * t)
            
            # Add to specific channels
            for ch in pattern['channels']:
                if ch < self.n_channels:
                    phase = np.random.rand() * 2 * np.pi
                    eeg[ch] += intent_signal * np.cos(phase)
        
        # Add artifacts occasionally (10% chance)
        if np.random.rand() < 0.1:
            eeg = self._add_artifacts(eeg)
        
        return eeg
    
    def _add_artifacts(self, eeg: np.ndarray) -> np.ndarray:
        """Add eye blink or muscle artifacts"""
        artifact_type = np.random.choice(['blink', 'muscle'])
        
        if artifact_type == 'blink':
            blink_sample = np.random.randint(50, eeg.shape[1] - 50)
            blink = signal.gaussian(100, 10) * 50
            for ch in [0, 1]:
                eeg[ch, blink_sample-50:blink_sample+50] += blink
        
        elif artifact_type == 'muscle':
            muscle_start = np.random.randint(0, eeg.shape[1] - 100)
            muscle = np.random.randn(100) * 20
            ch = np.random.randint(0, self.n_channels)
            eeg[ch, muscle_start:muscle_start+100] += muscle
        
        return eeg
    
    def generate_dataset(
        self, 
        n_trials_per_intent: int = 100,
        intents: List[str] = None,
        save_path: str = None
    ) -> Dict:
        """Generate complete dataset"""
        if intents is None:
            intents = list(self.intent_patterns.keys())
        
        all_data = []
        all_labels = []
        
        for intent in intents:
            print(f"Generating {n_trials_per_intent} trials for intent: {intent}")
            for _ in range(n_trials_per_intent):
                trial = self.generate_trial(intent)
                all_data.append(trial)
                all_labels.append(intent)
        
        # Convert to arrays
        data_array = np.array(all_data)
        labels_array = np.array(all_labels)
        
        # Shuffle
        indices = np.random.permutation(len(data_array))
        data_array = data_array[indices]
        labels_array = labels_array[indices]
        
        dataset = {
            'data': data_array,
            'labels': labels_array,
            'intents': intents,
            'fs': self.fs,
            'n_channels': self.n_channels,
            'generated_at': datetime.utcnow().isoformat()
        }
        
        # Save if path provided
        if save_path:
            save_path = Path(save_path)
            save_path.parent.mkdir(parents=True, exist_ok=True)
            
            np.savez_compressed(
                save_path,
                data=data_array,
                labels=labels_array,
                intents=intents,
                fs=self.fs,
                n_channels=self.n_channels
            )
            
            print(f"Dataset saved to {save_path}")
        
        return dataset

if __name__ == "__main__":
    # Generate synthetic dataset
    generator = SyntheticEEGGenerator()
    
    dataset = generator.generate_dataset(
        n_trials_per_intent=200,
        save_path='../data/synthetic/eeg_dataset.npz'
    )
    
    print(f"\nDataset generated:")
    print(f"  Shape: {dataset['data'].shape}")
    print(f"  Intents: {dataset['intents']}")
    print(f"  Total trials: {len(dataset['labels'])}")
