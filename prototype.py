"""Offline green-cover measurement from a fixed overhead RGB photograph."""
import argparse
import csv
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageOps

FIELDS = ["photo_id","origin","width_px","height_px","green_px","estimated_coverage_pct",
          "reference_coverage_pct","glare_pct","quality"]

def measure(path, box=None, origin="unverified", reference=None):
    with Image.open(path) as image:
        rgb=ImageOps.exif_transpose(image).convert("RGB")
        if box is not None:
            left,top,right,bottom=box
            if not (0<=left<right<=rgb.width and 0<=top<bottom<=rgb.height):
                raise ValueError("Crop must be a nonempty rectangle inside the image")
            rgb=rgb.crop(box)
        pixels=np.asarray(rgb,dtype=np.int16)
    red,green,blue=pixels.transpose(2,0,1)
    # Keep the complete tray area as the denominator, including glare and shadows.
    mask=(green>=45) & (green-red>=18) & (green-blue>=12)
    glare=float(np.mean(pixels.min(axis=2)>=240)*100)
    dark=float(np.mean(pixels.max(axis=2)<25)*100)
    flags=[]
    if glare>1:
        flags.append("glare")
    if dark>5:
        flags.append("dark")
    return [path.stem,origin,rgb.width,rgb.height,int(mask.sum()),round(100*float(mask.mean()),4),
            reference,round(glare,4),"+".join(flags) or "review_mask"]

def demo(dest):
    dest.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(5504)
    with (dest/"coverage.csv").open("w",encoding="utf8",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(FIELDS)
        for pct in (0,10,25,50,75,95,100):
            # Random squares represent a known binary cover area, independent of the classifier.
            truth=rng.permutation(100)<pct
            mask=truth.reshape(10,10).repeat(12,0).repeat(16,1)
            for exposure in (0.7,1.0,1.15):
                scene=np.where(mask[:,:,None],[68,148,52],[40,65,80])
                noisy=scene*exposure+rng.normal(0,4,scene.shape)
                path=dest/f"synthetic-{pct:03}-{exposure}.png"
                Image.fromarray(np.clip(noisy,0,255).astype(np.uint8)).save(path)
                row=measure(path,origin="synthetic",reference=pct)
                if abs(row[5]-pct)>0.5:
                    raise ValueError("Synthetic coverage error exceeds 0.5 percentage points")
                writer.writerow(row)
    print("21 synthetic cover/exposure combinations saved and checked")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest="action",required=True)
    measure_cmd=commands.add_parser("measure")
    measure_cmd.add_argument("files",type=Path,nargs="+")
    measure_cmd.add_argument("--box",nargs=4,type=int,metavar=("LEFT","TOP","RIGHT","BOTTOM"))
    commands.add_parser("demo").add_argument("folder",type=Path)
    args=parser.parse_args()
    if args.action=="demo":
        demo(args.folder)
    else:
        if len({p.stem for p in args.files})!=len(args.files):
            parser.error("Each photograph must have a unique file stem")
        rows=[measure(p,args.box) for p in args.files]
        writer=csv.writer(sys.stdout,lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(rows)
