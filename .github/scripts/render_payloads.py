"""Bounded, lossless transport of synthetic PNG evidence through GitHub checks.

This only transports bytes: a successful check does not assert visual correctness.
Small images keep the existing single-check format. Larger images require all
numbered parts and the shared SHA-256 digest before they can be reconstructed.
"""
import base64
import hashlib

PART_SIZE = 48000  # Below GitHub's check-output field limit, including the prefix.
MAX_PARTS = 8


def payloads(image, head_sha, run):
    raw = image.read_bytes()
    encoded = base64.b64encode(raw).decode("ascii")
    parts = [encoded[n:n + PART_SIZE] for n in range(0, len(encoded), PART_SIZE)] or [""]
    if len(parts) > MAX_PARTS:
        raise ValueError(f"Render {image.name} exceeds bounded evidence transport")
    digest = hashlib.sha256(raw).hexdigest()
    result = []
    for index, part in enumerate(parts, 1):
        suffix = f" [part {index} of {len(parts)}]" if len(parts) > 1 else ""
        prefix = f"PNG_BASE64_PART {index}/{len(parts)}\n" if len(parts) > 1 else "PNG_BASE64\n"
        result.append({
            "name": "Music player render review: " + image.stem + suffix,
            "head_sha": head_sha, "status": "completed", "conclusion": "success",
            "output": {
                "title": "Native synthetic render (not a device screenshot)",
                "summary": f"Source run {run}. PNG SHA-256 `{digest}`. "
                           f"Part {index}/{len(parts)}. This check transports visual evidence; "
                           "it does not assert visual correctness.",
                "text": prefix + part,
            },
        })
    return result
