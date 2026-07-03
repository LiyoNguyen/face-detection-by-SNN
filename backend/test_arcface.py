from app.ai.face_encoder import get_embedding

embedding = get_embedding(
    "uploads/Quang_Vinh/1.jpg"
)

if embedding is not None:
    print("Length:", len(embedding))
    print(embedding[:10])
else:
    print("Face not found")