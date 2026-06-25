# Fraud Detection Demo — Local Docker

A local demo of the fraud detection inference API.
Uses DistilBERT as a stand-in for a fine-tuned fraud model.

## Run it (3 commands)

```bash
# 1. Build the image (downloads model — takes 2-3 mins first time)
docker build -t fraud-demo .

# 2. Run it
docker run -p 8000:8000 fraud-demo

# 3. Test it (in a new terminal)
curl -X POST http://localhost:8000/v1/inference \
  -H "Content-Type: application/json" \
  -d '{
    "bid_id": "bid-001",
    "user_ip": "192.168.1.1",
    "user_agent": "Mozilla/5.0 Chrome/120",
    "domain": "news.example.com",
    "bid_price": 1.5
  }'
```

## Expected response

```json
{
  "bid_id": "bid-001",
  "is_fraud": false,
  "confidence": 0.9987,
  "latency_ms": 43.2,
  "action": "BID"
}
```

## API docs (auto-generated)

Open http://localhost:8000/docs in your browser.
FastAPI generates interactive docs automatically — you can test from the browser.

## What's happening

1. FastAPI receives a bid request
2. Converts it to text: "ip:192.168.1.1 agent:Mozilla/5.0 domain:news.example.com price:1.5"
3. DistilBERT classifies it
4. Returns fraud decision + confidence + latency

## In real production

- DistilBERT replaced with fine-tuned fraud detection model
- FastAPI replaced with vLLM (if model is LLM-based)
- Docker run replaced with kubectl apply on AKS
- GPU flag added: docker run --gpus all ...
