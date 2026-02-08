import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from pathlib import Path
import json

def train_intent_classifier(
    data_path: str = '../data/synthetic/eeg_dataset.npz',
    model_save_path: str = '../models/intent_classifier',
    epochs: int = 50,
    batch_size: int = 32
):
    """Train intent classifier model"""
    
    print("Loading dataset...")
    dataset = np.load(data_path, allow_pickle=True)
    X = dataset['data']
    y = dataset['labels']
    intents = dataset['intents'].tolist()
    
    print(f"Dataset shape: {X.shape}")
    print(f"Intents: {intents}")
    
    # Convert labels to indices
    label_to_idx = {label: idx for idx, label in enumerate(intents)}
    y_encoded = np.array([label_to_idx[label] for label in y])
    
    # One-hot encode labels
    y_onehot = tf.keras.utils.to_categorical(y_encoded, num_classes=len(intents))
    
    # Normalize data
    X_flat = X.reshape(X.shape[0], -1)
    scaler = StandardScaler()
    X_flat_norm = scaler.fit_transform(X_flat)
    X_norm = X_flat_norm.reshape(X.shape)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_norm, y_onehot, test_size=0.2, random_state=42, stratify=y_encoded
    )
    
    print(f"Training set shape: {X_train.shape}")
    print(f"Test set shape: {X_test.shape}")
    
    # Build model
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(8, 250)),
        tf.keras.layers.Conv1D(32, 5, activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling1D(2),
        tf.keras.layers.Conv1D(64, 5, activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling1D(2),
        tf.keras.layers.Conv1D(128, 5, activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.GlobalAveragePooling1D(),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dropout(0.4),
        tf.keras.layers.Dense(len(intents), activation='softmax')
    ])
    
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
        loss='categorical_crossentropy',
        metrics=['accuracy', tf.keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy')]
    )
    
    print("\nModel summary:")
    model.summary()
    
    # Callbacks
    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-6
        ),
        tf.keras.callbacks.ModelCheckpoint(
            f'{model_save_path}_checkpoint.h5',
            monitor='val_accuracy',
            save_best_only=True
        )
    ]
    
    # Train model
    print("\nTraining model...")
    history = model.fit(
        X_train, y_train,
        validation_split=0.1,
        epochs=epochs,
        batch_size=batch_size,
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluate model
    print("\nEvaluating model...")
    test_loss, test_acc, test_top3_acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"Test accuracy: {test_acc:.4f}")
    print(f"Test top-3 accuracy: {test_top3_acc:.4f}")
    
    # Save model
    Path(model_save_path).parent.mkdir(parents=True, exist_ok=True)
    model.save(f'{model_save_path}.h5')
    print(f"\nModel saved to {model_save_path}.h5")
    
    # Save metadata
    metadata = {
        'intents': intents,
        'test_accuracy': float(test_acc),
        'test_top3_accuracy': float(test_top3_acc),
        'model_architecture': 'Conv1D 3-layer with attention',
        'training_epochs': epochs,
        'batch_size': batch_size
    }
    
    with open(f'{model_save_path}_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    return model, history, metadata

if __name__ == "__main__":
    train_intent_classifier()
