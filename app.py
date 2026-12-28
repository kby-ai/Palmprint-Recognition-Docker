"""HTTP API for comparing two palm photos."""

import base64
import io
import os

from flask import Flask, jsonify, request
from PIL import Image, ImageOps
from waitress import serve

from palmsdk import (
    SDK_NO_ACTIVATED,
    SDK_PALM_ERROR,
    SDK_SUCCESS,
    featureExtraction,
    getMachineCode,
    initSDK,
    setActivation,
    similarityCalculation,
)

THRESHOLD = 0.65
FOLDER = os.path.dirname(os.path.abspath(__file__))
LICENSE_PATH = os.path.join(FOLDER, "license.txt")


def read_license():
    """License from the LICENSE variable or from license.txt."""
    text = os.environ.get("LICENSE", "").strip()
    if text:
        return text
    try:
        with open(LICENSE_PATH) as file:
            return file.read().strip()
    except (OSError, UnicodeDecodeError) as error:
        print("failed to read license.txt:", error)
        return ""


print("machineCode:", getMachineCode().decode())
license_text = read_license()
if not license_text:
    print("No license found. Request one for the machine code above.")
print("activation:", setActivation(license_text.encode()))
print("init:", initSDK(os.path.join(FOLDER, "models").encode()))

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024 * 1024


def compare(open1, open2):
    """Compare two photos. Each argument is a function returning a binary file."""
    images = []
    for number, open_file in enumerate((open1, open2), 1):
        try:
            # Apply the camera rotation, as the C++ loader does.
            image = ImageOps.exif_transpose(Image.open(open_file()))
            images.append(image.convert("RGB"))
        except Exception:
            return jsonify(resultCode=f"Failed to open file{number}")

    features = []
    for number, image in enumerate(images, 1):
        ret, feature = featureExtraction(image)
        if ret == SDK_NO_ACTIVATED:
            return jsonify(resultCode="SDK is not activated")
        if ret == SDK_PALM_ERROR:
            return jsonify(resultCode=f"No palm{number}")
        if ret != SDK_SUCCESS:
            return jsonify(resultCode=f"SDK error {ret}")
        features.append(feature)

    similarity = similarityCalculation(*features)
    return jsonify(
        resultCode="Ok",
        similarity=similarity,
        threshold=THRESHOLD,
        match=similarity > THRESHOLD,
    )


@app.route("/compare_palm", methods=["POST"])
def compare_palm():
    files = request.files
    return compare(lambda: files["file1"], lambda: files["file2"])


@app.route("/compare_palm_base64", methods=["POST"])
def compare_palm_base64():
    content = request.get_json()

    def decode(key):
        return lambda: io.BytesIO(base64.b64decode(content[key]))

    return compare(decode("base64_1"), decode("base64_2"))


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
