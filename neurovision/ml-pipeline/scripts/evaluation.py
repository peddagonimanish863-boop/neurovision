"""
NeuroVision Platform - ML Training Pipeline
Utilities for data preprocessing and model evaluation
"""

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_auc_score
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
import seaborn as sns

def evaluate_model(
    y_true: List[str],
    y_pred: List[str],
    intent_labels: List[str] = None
) -> Dict:
    """
    Comprehensive model evaluation
    
    Args:
        y_true: Ground truth labels
        y_pred: Predicted labels
        intent_labels: List of all intent labels
        
    Returns:
        Dictionary with evaluation metrics
    """
    
    accuracy = accuracy_score(y_true, y_pred)
    
    results = {
        'accuracy': accuracy,
        'confusion_matrix': confusion_matrix(y_true, y_pred),
        'classification_report': classification_report(y_true, y_pred, output_dict=True),
        'per_class_accuracy': {}
    }
    
    # Per-class accuracy
    for label in intent_labels or set(y_true):
        mask = np.array(y_true) == label
        if mask.sum() > 0:
            class_acc = accuracy_score(
                np.array(y_true)[mask],
                np.array(y_pred)[mask]
            )
            results['per_class_accuracy'][label] = class_acc
    
    return results

def plot_confusion_matrix(
    y_true: List[str],
    y_pred: List[str],
    intent_labels: List[str],
    save_path: str = None
):
    """Plot confusion matrix"""
    
    cm = confusion_matrix(y_true, y_pred, labels=intent_labels)
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(
        cm, 
        annot=True, 
        fmt='d', 
        cmap='Blues',
        xticklabels=intent_labels,
        yticklabels=intent_labels
    )
    plt.title('Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()

def plot_accuracy_curves(
    train_losses: List[float],
    val_losses: List[float],
    train_accs: List[float],
    val_accs: List[float],
    save_path: str = None
):
    """Plot training curves"""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Loss curve
    ax1.plot(train_losses, label='Train Loss')
    ax1.plot(val_losses, label='Val Loss')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Loss')
    ax1.set_title('Training Loss')
    ax1.legend()
    ax1.grid(True)
    
    # Accuracy curve
    ax2.plot(train_accs, label='Train Accuracy')
    ax2.plot(val_accs, label='Val Accuracy')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Accuracy')
    ax2.set_title('Training Accuracy')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
