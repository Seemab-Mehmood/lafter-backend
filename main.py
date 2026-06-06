 # main.py
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

# This allows your HTML website to talk to your backend safely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "LAFTER Engine Core is running!"}

@app.post("/analyze")
async def analyze_video(video: UploadFile = File(...)):
    # 1. In a fully realized app, you would process 'video.file' using OpenCV here.
    # 2. For your MVP launch, we simulate the processed metrics:
    laughter_score = random.randint(20, 95)
    interaction_score = random.randint(30, 90)
    mobility_score = random.randint(40, 85)
    
    # Apply your exact weighted framework
    weighted_total = (laughter_score * 0.6) + (interaction_score * 0.3) + (mobility_score * 0.1)
    weighted_total = round(weighted_total, 1)
    
    # Benchmark Threshold Logic
    if weighted_total <= 40:
        zone = "LETHAL"
        action = "Immediate psychological support required. Please connect with an on-call counselor."
    elif weighted_total <= 60:
        zone = "MODERATELY EFFICIENT"
        action = "Moderate zone. Consider introducing stress-relief breaks or a team decompression session."
    elif weighted_total <= 75:
        zone = "SATISFACTORY"
        action = "Satisfactory standing. Keep monitoring regular team interactions."
    else:
        zone = "GREEN ZONE"
        action = "Excellent mental health standing! Maintenance tip: Maintain current psychological safety metrics."

    return {
        "filename": video.filename,
        "metrics": {
            "laughter": laughter_score,
            "interaction": interaction_score,
            "mobility": mobility_score
        },
        "weighted_total_index": weighted_total,
        "zone_classification": zone,
        "recommended_action": action
    }
