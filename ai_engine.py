from PIL import Image

def run_blip_caption(image: Image.Image) -> str:
    # Person 1 will load BLIP-2 here
    return "A high-resolution satellite view of a diverse geographical area."

def run_scene_classifier(image: Image.Image) -> dict:
    # Person 1 will load their classification model here
    # Must return a dict with level, type, and confidence
    return {
        "level": "CRITICAL",
        "type": "Flood detected",
        "confidence": 94
    }

def run_grounding_dino(image: Image.Image, query: str) -> list:
    # Person 1 will load Grounding DINO here
    # Must return a list of dictionaries for the bounding boxes
    return [
        {"name": "Submerged Buildings", "confidence": 91, "color_theme": "danger"},
        {"name": "Waterlogged Roads", "confidence": 87, "color_theme": "warn"},
        {"name": "Vegetation Cover", "confidence": 79, "color_theme": "success"}
    ]

def run_vqa_chat(image: Image.Image, query: str) -> str:
    # Person 1 will load LLaVA here to answer the user's specific question
    return "Three optimal deployment zones identified — southeastern sector shows highest density of submerged residential structures."
