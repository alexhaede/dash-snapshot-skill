"""Pull usable photos out of the user's files, ready to embed in a page.

Usage:  python extract_images.py OUTPUT_DIR FILE [FILE ...]
Reads .pptx/.docx/.xlsx (images inside the zip) and .pdf (if PyMuPDF is
installed). Skips small images (icons, logos), downscales the rest to at most
1600 px wide as JPEG, and writes images.json listing each image with its
source file and size, so the page can cite where a photo came from.
Needs Pillow for resizing; without it, images are copied as they are.
"""
import io, json, os, sys, zipfile

MIN_SIDE = 500          # smaller than this is likely an icon or logo
MAX_WIDTH = 1600
EXTS = (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".bmp")

try:
    from PIL import Image
except ImportError:
    Image = None


def save(data, out_dir, name, source, found):
    if Image is None:
        path = os.path.join(out_dir, name)
        open(path, "wb").write(data)
        found.append({"file": path, "source": source, "resized": False})
        return
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception:
        return
    w, h = im.size
    if min(w, h) < MIN_SIDE:
        return
    if im.mode not in ("RGB", "L"):
        im = im.convert("RGB")
    if w > MAX_WIDTH:
        im = im.resize((MAX_WIDTH, round(h * MAX_WIDTH / w)))
    path = os.path.join(out_dir, os.path.splitext(name)[0] + ".jpg")
    im.save(path, "JPEG", quality=80, optimize=True)
    found.append({"file": path, "source": source, "width": im.size[0], "height": im.size[1]})


def from_zip(path, out_dir, found):
    base = os.path.splitext(os.path.basename(path))[0]
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if "/media/" in n and n.lower().endswith(EXTS):
                save(z.read(n), out_dir, f"{base}__{os.path.basename(n)}",
                     f"{os.path.basename(path)} ({n})", found)


def from_pdf(path, out_dir, found):
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print(f"skipped {path}: PyMuPDF not installed", file=sys.stderr)
        return
    base = os.path.splitext(os.path.basename(path))[0]
    doc = fitz.open(path)
    for pno, page in enumerate(doc, 1):
        for i, img in enumerate(page.get_images(full=True)):
            data = doc.extract_image(img[0])["image"]
            save(data, out_dir, f"{base}__p{pno}_{i}.img",
                 f"{os.path.basename(path)} (page {pno})", found)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    found = []
    for f in sys.argv[2:]:
        low = f.lower()
        if low.endswith((".pptx", ".docx", ".xlsx")):
            from_zip(f, out_dir, found)
        elif low.endswith(".pdf"):
            from_pdf(f, out_dir, found)
    json.dump(found, open(os.path.join(out_dir, "images.json"), "w"), indent=1)
    print(f"{len(found)} usable images -> {out_dir}/images.json")


if __name__ == "__main__":
    main()
