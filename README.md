# AI Hairstyle Try-On — Guide & Face-Shape Notebook

Free tools and code to answer two questions before a haircut:

1. **What is my face shape?** → run the notebook below on a selfie
2. **What would that hairstyle look like on me?** → use a hosted AI try-on tool

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/QuLi-ops/ai-hairstyle-try-on/blob/main/notebooks/face-shape-hairstyle.ipynb)

## What the notebook does

- Detects face landmarks with [MediaPipe Face Mesh](https://developers.google.com/mediapipe)
- Measures face length, forehead, cheekbone and jaw width
- Classifies one of 7 face shapes: oval, round, square, rectangular, heart, diamond, triangle
- Recommends flattering hairstyles per shape

Runs on the **free Colab CPU runtime**. No account needed, images never leave the notebook.

## Hosted AI try-on tools (no code)

| Tool | Notes |
|---|---|
| [AI Hairstyle Changer](https://aihairstylechanger.space/?utm_source=github&utm_medium=readme) | Free preview, 60+ hairstyles & colors, no signup |
| [HairstyleAI.ai](https://hairstyleai.ai) | 100+ styles, upload a photo |
| [Hair-style.ai](https://hair-style.ai) | Virtual hairstyle try-on |

*This list is maintained in good faith; tools change, pick whichever works for you.*

## Quick start

```bash
git clone https://github.com/QuLi-ops/ai-hairstyle-try-on
# then open notebooks/face-shape-hairstyle.ipynb in Jupyter or Colab
pip install mediapipe opencv-python
```

## Local face-shape detection (no notebook)

```bash
python detect_face_shape.py your_photo.jpg
```

## License

MIT
