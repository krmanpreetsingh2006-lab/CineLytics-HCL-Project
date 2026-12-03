import os
import re
import zlib
import base64

pdf_path = "CINELYTICS_Final_Project_Report.pdf"
size_bytes = os.path.getsize(pdf_path)
size_mb = size_bytes / (1024 * 1024)

print("=" * 70)
print("CINELYTICS FINAL PROJECT REPORT — PDF INTEGRITY VERIFICATION")
print("=" * 70)
print(f"File Path: {os.path.abspath(pdf_path)}")
print(f"File Size: {size_mb:.2f} MB ({size_bytes:,} bytes)")

with open(pdf_path, "rb") as f:
    data = f.read()

# Count pages
pages = re.findall(rb"/Type\s*/Page\b", data)
print(f"Total Pages: {len(pages)}")

# Count image XObjects
images = re.findall(rb"/Subtype\s*/Image\b", data)
print(f"Total Embedded Image XObjects: {len(images)}")

# Extract streams efficiently with find()
pos = 0
decompressed_texts = []
image_streams = 0
total_streams = 0

while True:
    s_idx = data.find(b"stream\n", pos)
    offset = 7
    if s_idx == -1:
        s_idx = data.find(b"stream\r\n", pos)
        offset = 9
        if s_idx == -1:
            break

    e_idx = data.find(b"endstream", s_idx + offset)
    if e_idx == -1:
        break

    total_streams += 1
    # Check preceding header
    dict_start = data.rfind(b"<<", 0, s_idx)
    header = data[dict_start:s_idx].decode("latin1", errors="ignore")
    raw = data[s_idx + offset : e_idx].strip()
    pos = e_idx + 9

    if "/Subtype /Image" in header:
        image_streams += 1
        continue

    if raw.endswith(b"~>"):
        raw = raw[:-2]

    # Content stream decoding
    try:
        a85_input = b"<~" + raw + b"~>"
        a85 = base64.a85decode(a85_input, adobe=True)
        txt = zlib.decompress(a85).decode("latin1", errors="ignore")
        decompressed_texts.append(txt)
    except Exception:
        try:
            txt = zlib.decompress(raw).decode("latin1", errors="ignore")
            decompressed_texts.append(txt)
        except Exception:
            pass

combined = "\n".join(decompressed_texts)
print(f"Found {total_streams} total streams ({image_streams} images, {len(decompressed_texts)} text content streams).")
print(f"Total decompressed text length: {len(combined):,} characters.")

terms = [
    "CINELYTICS",
    "Movie Ratings & Box-Office Intelligence",
    "TMDB Rating",
    "Cinematic Overview",
    "Genre Intelligence",
    "Box Office & Profitability",
    "Movie Explorer & Data Quality",
    "Relational Entity-Relationship Diagram",
    "Live Power BI Desktop Interactive Implementation",
    "High-Fidelity Power BI Desktop Design Mockup",
    "$395.10B",
    "$139.50B",
    "$260.22B",
    "12,188",
    "4,803",
    "Action",
    "Drama",
    "Animation",
    "Avatar",
    "Oracle SQL",
    "ReportLab"
]

print("\n--- Key Terms, Values & Section Checks ---")
for t in terms:
    count = combined.count(t)
    status = "PASS" if count > 0 else "FAIL"
    print(f"  [{status}] '{t}': {count} match(es)")

print("\n--- Strict Negative Integrity Rules ---")
# IMDb check: must not be used as rating column name
imdb_rating_count = combined.count("IMDb Rating")
imdb_ratings_count = combined.count("imdb_rating")
print(f"  'IMDb Rating' occurrences: {imdb_rating_count} (Must be 0: {'PASS' if imdb_rating_count == 0 else 'FAIL'})")
print(f"  'imdb_rating' occurrences: {imdb_ratings_count} (Must be 0: {'PASS' if imdb_ratings_count == 0 else 'FAIL'})")

print("=" * 70)
