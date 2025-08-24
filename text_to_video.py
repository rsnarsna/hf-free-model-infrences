import os
from huggingface_hub import InferenceClient
import dotenv

dotenv.load_dotenv()

client = InferenceClient(
    provider="replicate",
    api_key=os.environ["HF_TOKEN"],
)

# Call the video generation
video_stream = client.text_to_video(
    "A young man walking on the street",
    model="Wan-AI/Wan2.2-TI2V-5B",
)

# Save the video output locally
output_path = os.path.join(os.getcwd(), "generated_video.mp4")

with open(output_path, "wb") as f:
    for chunk in video_stream:
        if isinstance(chunk, bytes):   # ✅ ensure only bytes are written
            f.write(chunk)

print(f"✅ Video saved at {output_path}")
