"""Gradio demo. Runs on the host and calls the API of the Docker container."""

import base64
import html
import io
import os

import gradio as gr
from PIL import Image, ImageOps
import requests

API_URL = os.environ.get("API_URL", "http://127.0.0.1:8084")
# Same height for both photos: the window height minus the rest of the page.
PANEL_HEIGHT = "max(240px, calc(100vh - 460px))"
EXAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "palm_examples")

MATCH_ICON = '<svg fill="green" width="19" height="32" viewBox="0 0 19 32"><path d="M0 13.92V10.2H19V13.92H0ZM0 21.64V17.92H19V21.64H0Z"></path></svg>'
NO_MATCH_ICON = '<svg fill="red" width="19" height="32" viewBox="0 0 19 32"><path d="M0 13.92V10.2H19V13.92H0ZM0 21.64V17.92H19V21.64H0Z"></path><path d="M14.08 0H18.08L5.08 32H1.08L14.08 0Z"></path></svg>'


def thumbnail(path):
    image = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    image.thumbnail((300, 300))
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG")
    data = base64.b64encode(buffer.getvalue()).decode()
    return f'<img src="data:image/jpeg;base64,{data}" style="width: 120px; height: auto;"/>'


def compare_palm(path1, path2):
    if not path1 or not path2:
        return "Select two palm photos"
    try:
        with open(path1, "rb") as file1, open(path2, "rb") as file2:
            response = requests.post(
                API_URL + "/compare_palm",
                files={"file1": file1, "file2": file2},
                timeout=60,
            )
        response.raise_for_status()
        result = response.json()
    except requests.RequestException as error:
        return html.escape(f"Cannot use the API at {API_URL}: {error}")

    if result["resultCode"] != "Ok":
        return html.escape(result["resultCode"])
    icon = MATCH_ICON if result["match"] else NO_MATCH_ICON
    text = "Same palm" if result["match"] else "Different palms"
    return (
        '<div style="display: flex; flex-direction: column; align-items: center; gap: 10px;">'
        '<div style="display: flex; align-items: center; gap: 20px;">'
        f"{thumbnail(path1)}{icon}{thumbnail(path2)}</div>"
        f"<div>{text}. Similarity: {result['similarity']:.4f}</div></div>"
    )


def examples(*names):
    return [os.path.join(EXAMPLES, name) for name in names]


with gr.Blocks(title="KBY-AI Palmprint Recognition") as demo:
    gr.Markdown("# KBY-AI Palmprint Recognition\nCompare two photos of an open, upright palm.")
    with gr.Row():
        with gr.Column(scale=7):
            with gr.Row():
                with gr.Column():
                    image_input1 = gr.Image(
                        type="filepath", label="Palm 1", height=PANEL_HEIGHT
                    )
                    gr.Examples(
                        examples("palm1_l1.jpg", "palm2_r1.jpg", "palm3_r1.jpg"),
                        inputs=image_input1,
                    )
                with gr.Column():
                    image_input2 = gr.Image(
                        type="filepath", label="Palm 2", height=PANEL_HEIGHT
                    )
                    gr.Examples(
                        examples("palm1_l2.jpg", "palm2_r2.jpg", "palm3_r2.jpg"),
                        inputs=image_input2,
                    )
            compare_button = gr.Button("Compare Palm", variant="primary", size="lg")
        with gr.Column(scale=3):
            result_output = gr.HTML()

    compare_button.click(
        compare_palm, inputs=[image_input1, image_input2], outputs=result_output
    )

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=9004)
