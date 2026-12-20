"""Compare two printed bars relative to the horizontal frame. No new ground fit."""
import json
from pathlib import Path


def compare():
    results = Path(__file__).resolve().parents[1] / "data" / "pressat-results.json"
    fitted = json.loads(results.read_text())["Figure53"]["scaleMpx_angleDeg"][0]
    # Native embedded image, x right and y down. Outer frame x readings
    # near 94% of image height, then left and right ticks of the 800 m bar.
    frames = {
        "RU48": ((2213, 1486), (46, 1591, 1396), (1449, 1559, 1427)),
        "EN53": ((4000, 2658), (83, 2842, 2498), (2588, 2786, 2551)),
    }
    spans = {}
    for name, ((width, height), (left, right, row), (zero, end, baseline)) in frames.items():
        assert 0 <= left < zero < end < right < width
        assert 0 < row < baseline < height
        spans[name] = 800 * (right-left) / (end-zero)
        print(f"{name}: {800/(end-zero):.3f} m/px, implied frame {spans[name]:.0f} m")
    print(f"Relative difference: {100*(spans['RU48']/spans['EN53']-1):.2f}%")
    left, right, _ = frames["EN53"][1]
    for name, span in spans.items():
        print(f"English fitted width vs {name} bar: {100*(fitted*(right-left)/span-1):+.1f}%")


if __name__ == "__main__":
    compare()
