from fastapi import APIRouter, WebSocket
from fastapi.responses import PlainTextResponse
from app.services.reporting import reporting_service
import asyncio
import random
import json

router = APIRouter()

@router.get("/generate")
async def generate_report():
    report = await reporting_service.generate_daily_report()
    return PlainTextResponse(report, media_type="text/csv")

@router.websocket("/stream")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Simulate real-time metrics
            metrics = {
                "revenue": random.randint(100, 1000),
                "active_users": random.randint(50, 200),
                "sales": random.randint(1, 10),
                "timestamp": asyncio.get_event_loop().time()
            }
            
            # Simulate business events
            event_types = ["info", "success", "warning", "error"]
            event_messages = [
                "New order placed",
                "Payment processed",
                "High server load detected",
                "Database backup completed",
                "User registered",
                "Inventory low for item #42"
            ]
            
            should_send_event = random.random() > 0.7 # 30% chance of event
            event = None
            if should_send_event:
                event = {
                    "id": str(random.randint(1000, 9999)),
                    "message": random.choice(event_messages),
                    "type": random.choice(event_types),
                    "timestamp": asyncio.get_event_loop().time()
                }

            data = {
                "metrics": metrics,
                "event": event
            }
            
            await websocket.send_text(json.dumps(data))
            await asyncio.sleep(2) # Update every 2 seconds
    except Exception as e:
        print(f"WebSocket error: {e}")
