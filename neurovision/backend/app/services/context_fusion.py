import numpy as np
from typing import Dict, List, Optional
from app.core.config import settings

class ContextFusionEngine:
    def __init__(self):
        self.context_weights = {
            'neural': 0.6,
            'visual': 0.25,
            'temporal': 0.15
        }
    
    async def fuse_contexts(
        self,
        neural_intent: Dict,
        visual_context: Optional[Dict] = None,
        temporal_context: Optional[Dict] = None
    ) -> Dict:
        """
        Fuse neural intent with visual and temporal context
        """
        intent = neural_intent['predicted_intent']
        base_confidence = neural_intent['confidence']
        
        # Adjust based on visual context
        visual_boost = 0.0
        if visual_context:
            intent, visual_boost = self._apply_visual_context(
                intent, base_confidence, visual_context
            )
            confidence = base_confidence * (1 + visual_boost)
        else:
            confidence = base_confidence
        
        # Adjust based on temporal context
        temporal_boost = 0.0
        if temporal_context:
            temporal_boost = self._apply_temporal_context(
                intent, temporal_context
            )
            confidence = confidence * (1 + temporal_boost)
        
        # Cap confidence at 0.99
        confidence = min(confidence, 0.99)
        
        # Determine action
        action = self._determine_action(intent, confidence)
        
        return {
            "final_intent": intent,
            "confidence": confidence,
            "action": action,
            "neural_component": base_confidence,
            "visual_boost": visual_boost,
            "temporal_boost": temporal_boost
        }
    
    def _apply_visual_context(
        self, 
        intent: str, 
        confidence: float, 
        visual: Dict
    ) -> tuple:
        """Boost confidence based on visual context"""
        boost = 0.0
        modified_intent = intent
        
        detected_objects = visual.get('detected_objects', [])
        
        # Intent-specific boosts
        if intent == 'translate':
            for obj in detected_objects:
                if obj.get('type') == 'text' and obj.get('language') != 'en':
                    boost += 0.3
                    break
        
        elif intent == 'call':
            for obj in detected_objects:
                if obj.get('type') in ['person', 'contact']:
                    boost += 0.25
                    break
        
        elif intent == 'navigate':
            for obj in detected_objects:
                if obj.get('type') in ['location', 'address', 'poi']:
                    boost += 0.2
                    break
        
        return modified_intent, boost
    
    def _apply_temporal_context(
        self, 
        intent: str, 
        temporal: Dict
    ) -> float:
        """Boost confidence based on recent actions"""
        boost = 0.0
        recent_intents = temporal.get('recent_intents', [])
        
        if recent_intents and recent_intents[-1] == intent:
            boost += 0.1
        
        if len(recent_intents) >= 3:
            if recent_intents[-1] == recent_intents[-3] == intent:
                boost += 0.15
        
        return boost
    
    def _determine_action(self, intent: str, confidence: float) -> str:
        """Determine what action to take based on confidence"""
        if confidence > 0.85:
            return "execute"
        elif confidence > 0.6:
            return "confirm"
        else:
            return "ignore"

# Global fusion engine
fusion_engine = ContextFusionEngine()
