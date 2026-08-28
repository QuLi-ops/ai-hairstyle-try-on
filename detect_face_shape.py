#!/usr/bin/env python3
"""Detect face shape from a photo using MediaPipe Face Mesh.

Usage:
    python detect_face_shape.py your_photo.jpg
"""
import sys
import math

import cv2
import numpy as np
import mediapipe as mp


def dist(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def classify_face_shape(length, forehead, cheek, jaw):
    r = length / max(cheek, 1e-6)          # face length / cheek width
    jc = jaw / max(cheek, 1e-6)            # jaw / cheek
    fh = forehead / max(cheek, 1e-6)       # forehead / cheek
    if jc < 0.75 and fh >= 0.95:  return "Heart"
    if cheek > forehead and cheek > jaw and jc < 0.85: return "Diamond"
    if jaw > forehead:            return "Triangle (pear)"
    if r >= 1.5 and jc >= 0.9:    return "Rectangular / Oblong"
    if r >= 1.4:                  return "Oval (long)"
    if r < 1.2 and jc >= 0.9:     return "Square"
    if r < 1.2:                   return "Round"
    return "Oval"


STYLES = {
    "Oval": "Almost everything: buzz cut, quiff, pompadour, fringe, slick back",
    "Oval (long)": "Side part, fringe, mid-length waves - add width, avoid extra height",
    "Round": "Faux hawk, quiff, pompadour, undercut - add height, keep sides tight",
    "Square": "Textured crop, side part, buzz cut - soften corners, avoid flat tops",
    "Rectangular / Oblong": "Fringe, side part, medium length - avoid tall volume",
    "Heart": "Side-swept fringe, medium waves, chin-length bob - balance a wide forehead",
    "Diamond": "Fringe, textured crop - cover a narrow forehead, soften cheekbones",
    "Triangle (pear)": "Fuller top (pompadour, quiff) - balance a wider jaw",
}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    img = cv2.imread(sys.argv[1])
    if img is None:
        print(f"Could not read image: {sys.argv[1]}")
        sys.exit(1)

    with mp.solutions.face_mesh.FaceMesh(
        static_image_mode=True, max_num_faces=1, refine_landmarks=True
    ) as fm:
        res = fm.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        if not res.multi_face_landmarks:
            print("No face detected - use a clear, front-facing photo.")
            sys.exit(2)
        lm = res.multi_face_landmarks[0].landmark
        P = lambda i: (lm[i].x * img.shape[1], lm[i].y * img.shape[0])
        length = dist(P(10), P(152))
        forehead = dist(P(21), P(251))
        cheek = dist(P(234), P(454))
        jaw = dist(P(172), P(397))
        shape = classify_face_shape(length, forehead, cheek, jaw)

    print(f"face length   : {length:.1f} px")
    print(f"forehead width: {forehead:.1f} px")
    print(f"cheek width   : {cheek:.1f} px")
    print(f"jaw width     : {jaw:.1f} px")
    print(f"FACE SHAPE    : {shape}")
    print(f"FLATTERING    : {STYLES.get(shape, STYLES['Oval'])}")
    print("\nSee styles on your own photo: https://aihairstylechanger.space/?utm_source=github&utm_medium=script")


if __name__ == "__main__":
    main()
