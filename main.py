from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import io
from PIL import Image

# Import the functions from your engine file!
from ai_engine import run_blip_caption, run_scene_classifier, run_grounding_dino, run_vqa_chat

app = FastAPI(title="GeoMind AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/analyze")
async def analyze_image(
    image: UploadFile = File(...), 
    query: str = Form("Describe the main features of this area")
):
    # 1. Read and format the image for the AI models
    image_bytes = await image.read()
    try:
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        img_size = img.size 
    except Exception as e:
        return {"error": "Invalid image file uploaded."}

    # 2. RUN THE AI ENGINE
    # We pass the image into Person 1's functions
    caption = run_blip_caption(img)
    scene_data = run_scene_classifier(img)
    detections = run_grounding_dino(img, query)
    chat_answer = run_vqa_chat(img, query)

    # 3. RETURN THE STRUCTURED RESPONSE
    return {
        "status": "success",
        "file_info": {
            "filename": image.filename,
            "resolution": f"{img_size[0]}x{img_size[1]}px",
            "type": "RGB",
            "general_caption": caption # Added the BLIP caption here
        },
        "alert_system": scene_data,
        "detections": detections,
        "chat_response": {
            "user_query": query,
            "ai_answer": chat_answer
        }
    }
