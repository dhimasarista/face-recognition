from fastapi import APIRouter, status
from pydantic import BaseModel
import base64
import datetime
import os

router = APIRouter()

class ImageData(BaseModel):
    image: str

@router.post("/capture", status_code=status.HTTP_201_CREATED)
def capture_image(data: ImageData):
    """
    Receives a base64 encoded image and saves it to the 'storage/emp_images' directory.
    """
    try:
        # The base64 string might come with a data URI scheme, e.g., "data:image/png;base64,..."
        # We need to strip that header to get the pure base64 data.
        header, encoded = data.image.split(",", 1)
        image_data = base64.b64decode(encoded)

        # Use the new directory as requested by the user
        save_dir = os.path.join("storage", "emp_images")
        os.makedirs(save_dir, exist_ok=True)

        # Generate a unique filename
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        file_path = os.path.join(save_dir, f"capture_{timestamp}.png")

        # Save the image
        with open(file_path, "wb") as f:
            f.write(image_data)

        return {"message": "Image captured successfully", "file_path": file_path}
    except Exception as e:
        return {"error": str(e)}, 500
