from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
import time

app = FastAPI(title="Fraud Detection Inference API")

# Load model once at startup — not on every request
print("Loading fraud detection model...")
classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english",  
    # SST-2 is a sentiment model — we're repurposing it as fraud/legit
    # In real life this would be your fine-tuned fraud detection model
)
print("Model loaded and ready.")


# This is what a bid request looks like
class BidRequest(BaseModel):
    bid_id: str
    user_ip: str
    user_agent: str
    domain: str
    bid_price: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/inference")
def detect_fraud(bid: BidRequest):
    start = time.time()

    # Convert bid request fields into text the model can read
    # In real life the ML team defines this feature engineering
    input_text = (
        f"ip:{bid.user_ip} agent:{bid.user_agent} "
        f"domain:{bid.domain} price:{bid.bid_price}"
    )

    result = classifier(input_text)[0]
    latency_ms = round((time.time() - start) * 1000, 2)

    # SST-2 returns POSITIVE/NEGATIVE — we map that to legit/fraud
    is_fraud = result["label"] == "NEGATIVE"

    return {
        "bid_id": bid.bid_id,
        "is_fraud": is_fraud,
        "confidence": round(result["score"], 4),
        "latency_ms": latency_ms,
        "action": "SKIP" if is_fraud else "BID"
    }
