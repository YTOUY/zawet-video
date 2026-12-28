"""Render a captioned MP4 storyboard locally."""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageOps, ImageFont, ImageDraw

SIZES = {"vertical": (1080, 1920), "wide": (1920, 1080), "square": (1080, 1080)}


def render(plan, target, font):
    doc = json.loads(plan.read_text(encoding="utf-8-sig"))
    slides = doc["slides"]
    if not 1 <= len(slides) <= 60:
        raise ValueError("Use 1–60 slides")
    width, height = SIZES[doc["format"]]
    face = ImageFont.truetype(font, 58)
    base = plan.resolve().parent
    target = target.resolve()
    if target.exists() or target.suffix.lower() != ".mp4":
        raise ValueError("Choose a new .mp4 filename")
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, scene in enumerate(slides):
            source = (base / scene["image"]).resolve()
            frames = round(float(scene["seconds"]) * 24)
            if not source.is_relative_to(base) or not 12 <= frames <= 720:
                raise ValueError("Keep images in the project and durations within 0.5–30 s")
            card = Image.new("RGB", (width, height), doc.get("background", "#15191c"))
            draw = ImageDraw.Draw(card)
            lines = []
            for word in scene.get("caption", "").split():
                if lines and face.getlength(lines[-1] + " " + word) <= width - 144:
                    lines[-1] += " " + word
                else:
                    lines.append(word)
            if len(lines) > 3 or any(face.getlength(x) > width - 144 for x in lines):
                raise ValueError(f"Shorten caption {i+1}")
            top = 72 + 76 * len(lines)
            for j, line in enumerate(lines):
                draw.text((width//2, 60 + j*76), line, font=face, anchor="mt", fill="white")
            with Image.open(source) as image:
                photo = ImageOps.contain(ImageOps.exif_transpose(image).convert("RGBA"),
                                         (width-112, height-top-100))
                card.paste(photo, ((width-photo.width)//2, top+(height-top-photo.height-100)//2), photo)
            card.save(Path(tmp)/"frame.png")
            part = f"{i}.mp4"
            zoom = f"1+0.035*on/{frames}" if scene.get("zoom", True) else "1"
            vf = (f"scale=iw*2:ih*2,zoompan=z='{zoom}':x='iw/2-iw/zoom/2':"
                  f"y='ih/2-ih/zoom/2':d={frames}:s={width}x{height}:fps=24,format=yuv420p")
            subprocess.run(["ffmpeg","-v","error","-i","frame.png","-vf",vf,"-c:v","libx264",
                            "-preset","veryfast","-crf","18",part], check=True, cwd=tmp)
            parts.append(f"file '{part}'")
        Path(tmp,"parts.txt").write_text("\n".join(parts), encoding="ascii")
        subprocess.run(["ffmpeg","-v","error","-f","concat","-i","parts.txt","-c","copy",
                        "-movflags","+faststart","-n",str(target)], check=True, cwd=tmp)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("plan", type=Path)
    cli.add_argument("target", type=Path)
    cli.add_argument("--font", default=next((x for x in ["C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if Path(x).exists()), "DejaVuSans.ttf"))
    opts = cli.parse_args()
    render(opts.plan, opts.target, opts.font)

