import cv2
import insightface

face_app = insightface.app.FaceAnalysis(
    name="buffalo_l"
)

face_app.prepare(
    ctx_id=-1,  # CPU
    det_size=(640, 640)
)


def get_embedding(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return None

    faces = face_app.get(image)

    if len(faces) == 0:
        return None

    return faces[0].embedding