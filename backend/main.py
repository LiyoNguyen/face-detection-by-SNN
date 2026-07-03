from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

import os
import base64
from pathlib import Path

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"

Path(UPLOAD_DIR).mkdir(exist_ok=True)


@app.get("/")
def root():
    return {
        "message": "Identity Verification API"
    }


@app.post("/register")
async def register(request: Request):

    data = await request.json()

    name = data["name"]
    images = data["images"]

    # Tạo thư mục người dùng
    user_folder = os.path.join(
        UPLOAD_DIR,
        name.replace(" ", "_")
    )

    Path(user_folder).mkdir(
        parents=True,
        exist_ok=True
    )

    # Lưu từng ảnh
    for index, image_data in enumerate(images):

        # bỏ phần header:
        # data:image/jpeg;base64,
        image_data = image_data.split(",")[1]

        image_bytes = base64.b64decode(
            image_data
        )

        image_path = os.path.join(
            user_folder,
            f"{index + 1}.jpg"
        )

        with open(image_path, "wb") as f:
            f.write(image_bytes)

    print("=" * 50)
    print("USER:", name)
    print("TOTAL IMAGES:", len(images))
    print("SAVED TO:", user_folder)
    print("=" * 50)

    return {
        "status": "success",
        "user": name,
        "total_images": len(images),
        "folder": user_folder
    }