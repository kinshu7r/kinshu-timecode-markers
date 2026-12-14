"""Convert frame-indexed production markers to non-drop timecode and tabular text."""
import argparse
import json
from pathlib import Path

import csv
import io


def run(data):
    fps = data["fps"]
    if type(fps) is not int or not 1 <= fps <= 120:
        raise ValueError("fps must be an integer from 1 to 120 for non-drop timecode")
    for marker in data["markers"]:
        if type(marker["frame"]) is not int or marker["frame"] < 0:
            raise ValueError("frame indices must be nonnegative integers")
    output = io.StringIO(newline="")
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(["timecode", "frame", "label"])
    for marker in sorted(data["markers"], key=lambda row: row["frame"]):
        frame = marker["frame"]
        whole_seconds, remainder = divmod(frame, fps)
        minutes, seconds = divmod(whole_seconds, 60)
        hours, minutes = divmod(minutes, 60)
        writer.writerow([f"{hours:02}:{minutes:02}:{seconds:02}:{remainder:02}", frame, marker["label"]])
    return {"tsv": output.getvalue()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
