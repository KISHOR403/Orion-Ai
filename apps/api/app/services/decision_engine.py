from app.models.event import Event

class DecisionEngine:
    def __init__(self):
        pass

    async def analyze_event(self, event: Event) -> dict:
        recommendation = "No action needed"
        confidence = 0.5
        
        if event.priority == "high":
            recommendation = "Escalate to Priority 1"
            confidence = 0.9
        elif event.event_type == "stock_low":
            recommendation = "Trigger Reorder"
            confidence = 0.95
            
        return {
            "recommendation": recommendation, 
            "confidence": confidence,
            "event_id": event.event_id
        }

decision_engine = DecisionEngine()
