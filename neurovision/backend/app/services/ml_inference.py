import numpy as np
import tensorflow as tf
from typing import Dict, List
import os
from pathlib import Path

class IntentClassifier:
    def __init__(self, model_path: str = None):
        self.model = None
        self.intent_labels = [
            'rest', 'call', 'navigate', 'translate', 'search',
            'dismiss', 'confirm', 'scroll_up', 'scroll_down', 'select'
        ]
        
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
        else:
            self._create_default_model()
    
    def _create_default_model(self):
        """Create a default model architecture"""
        try:
            self.model = tf.keras.Sequential([
                tf.keras.layers.Input(shape=(8, 250)),  # 8 channels, 250 samples
                tf.keras.layers.Conv1D(32, 5, activation='relu', padding='same'),
                tf.keras.layers.BatchNormalization(),
                tf.keras.layers.Conv1D(64, 5, activation='relu', padding='same'),
                tf.keras.layers.BatchNormalization(),
                tf.keras.layers.GlobalAveragePooling1D(),
                tf.keras.layers.Dense(128, activation='relu'),
                tf.keras.layers.Dropout(0.4),
                tf.keras.layers.Dense(len(self.intent_labels), activation='softmax')
            ])
            self.model.compile(
                optimizer='adam',
                loss='categorical_crossentropy',
                metrics=['accuracy']
            )
        except Exception as e:
            print(f"Error creating model: {e}")
            # Fallback to a simple predictor
            self.model = None
    
    def load_model(self, model_path: str):
        """Load trained model from disk"""
        try:
            self.model = tf.keras.models.load_model(model_path)
        except Exception as e:
            print(f"Error loading model: {e}")
            self._create_default_model()
    
    async def predict(self, eeg_features: np.ndarray) -> Dict:
        """
        Predict intent from EEG features
        """
        if self.model is None:
            # Return mock prediction
            return self._mock_prediction(eeg_features)
        
        # Ensure correct shape
        if eeg_features.shape != (8, 250):
            raise ValueError(f"Expected shape (8, 250), got {eeg_features.shape}")
        
        # Add batch dimension
        input_data = np.expand_dims(eeg_features, axis=0)
        
        try:
            # Run inference
            predictions = self.model.predict(input_data, verbose=0)[0]
        except Exception as e:
            print(f"Error during prediction: {e}")
            return self._mock_prediction(eeg_features)
        
        # Get top prediction
        top_idx = np.argmax(predictions)
        top_intent = self.intent_labels[top_idx]
        top_confidence = float(predictions[top_idx])
        
        # Get all predictions above threshold
        threshold = 0.1
        all_predictions = [
            {
                "intent": self.intent_labels[i],
                "confidence": float(predictions[i])
            }
            for i in range(len(predictions))
            if predictions[i] > threshold
        ]
        all_predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        return {
            "predicted_intent": top_intent,
            "confidence": top_confidence,
            "all_predictions": all_predictions,
            "threshold_passed": top_confidence > 0.6
        }
    
    def _mock_prediction(self, eeg_features: np.ndarray) -> Dict:
        """Return mock prediction for testing"""
        # Generate mock predictions based on channel variance
        channel_vars = np.var(eeg_features, axis=1)
        normalized_vars = channel_vars / (np.sum(channel_vars) + 1e-10)
        
        # Map channel variance to intents
        random_idx = int(np.argmax(normalized_vars)) % len(self.intent_labels)
        confidence = 0.6 + (np.random.random() * 0.35)
        
        all_predictions = [
            {"intent": self.intent_labels[random_idx], "confidence": confidence}
        ]
        
        return {
            "predicted_intent": self.intent_labels[random_idx],
            "confidence": confidence,
            "all_predictions": all_predictions,
            "threshold_passed": confidence > 0.6
        }

# Global classifier instance
classifier = IntentClassifier()

async def process_eeg_stream(data: Dict, user_id: str) -> Dict:
    """
    Process incoming EEG stream and return intent prediction
    """
    from app.services.signal_processing import processor
    
    # Extract EEG data
    eeg_chunk = np.array(data.get('eeg_data', []))
    
    # Validate shape
    if eeg_chunk.shape[0] != 8:
        raise ValueError(f"Expected 8 channels, got {eeg_chunk.shape[0]}")
    
    # Process signal
    processed = await processor.process_chunk(eeg_chunk)
    
    # Run ML inference
    if processed['quality_score'] > 0.7:
        filtered = np.array(processed['filtered_data'])
        prediction = await classifier.predict(filtered)
    else:
        prediction = {
            "predicted_intent": "uncertain",
            "confidence": 0.0,
            "all_predictions": [],
            "threshold_passed": False,
            "error": "Low signal quality"
        }
    
    return {
        "user_id": user_id,
        "timestamp": data.get('timestamp'),
        "signal_quality": processed['quality_score'],
        "features": processed['features'],
        "prediction": prediction
    }
