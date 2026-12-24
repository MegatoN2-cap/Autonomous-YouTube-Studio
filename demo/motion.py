"""Compare ideal and pixel-rounded positions on a synthetic camera track."""
from pathlib import Path
import argparse
import math


def analyze(distance, frames):
    if frames < 2 or not math.isfinite(distance) or distance <= 0:
        raise ValueError("Use positive travel and at least two frames")
    ideal = [distance * i / (frames - 1) for i in range(frames)]
    rounded = [round(x) for x in ideal]
    holds = sum(a == b for a, b in zip(rounded, rounded[1:]))
    error = max(abs(x - y) for x, y in zip(ideal, rounded))
    return ideal, rounded, holds, error


def chart(distance, frames):
    ideal, rounded, holds, error = analyze(distance, frames)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 380" width="1100" height="380">',
             '<rect width="1100" height="380" rx="18" fill="#0c1626"/>',
             '<g font-family="Arial, sans-serif" fill="#ecf4fd">']

    def label(x, y, value, size=16, color="#ecf4fd"):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{value}</text>')

    mint, gold = "#54e7cf", "#ffb36b"
    label(44, 42, "BETWEEN THE SAVES    /    MOTION LAB     +     01", 16, mint)
    label(44, 91, "What happens when a camera moves less than a pixel per frame?", 30)
    label(44, 134, "Position (px)", 16, "#bbcbde")
    label(345, 134, "Ideal position", 17, mint)
    label(505, 134, "Rounded position", 17, gold)
    top = max(distance, max(rounded))
    for tick in range(5):
        y = 315 - tick * 40
        label(44, y + 5, f"{top*tick/4:g}", 14)
        parts.append(f'<path d="M92 {y} H706" stroke="#283955"/>')
    for data, color in [(ideal, mint), (rounded, gold)]:
        points = " ".join(f"{92+614*i/(frames-1):.3f},{315-160*v/top:.3f}" for i,v in enumerate(data))
        parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" points="{points}"/>')
    label(92, 347, "Frame 0")
    label(620, 347, f"Frame {frames-1}")
    label(760, 186, f"{holds} / {frames-1}", 40, gold)
    label(760, 214, "steps with no movement")
    label(760, 271, f"{error:.3f} px", 36, mint)
    label(760, 299, "maximum position error")
    label(760, 347, "Synthetic linear pan", 15, "#bbcbde")
    return "\n".join(parts + ["</g></svg>"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--distance", type=float, default=15)
    parser.add_argument("--frames", type=int, default=61)
    args = parser.parse_args()
    output = Path(__file__).with_name("motion.svg")
    output.write_text(chart(args.distance, args.frames), encoding="utf-8")
    print(output)
