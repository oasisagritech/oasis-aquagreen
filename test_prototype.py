import csv
import subprocess
import sys
from pathlib import Path

from PIL import Image
import pytest
from prototype import measure, demo

def test_synthetic_series(tmp_path):
    demo(tmp_path)
    with (tmp_path/"coverage.csv").open() as stream:
        rows=list(csv.DictReader(stream))
    assert len(rows)==21
    assert all(abs(float(r["estimated_coverage_pct"])-float(r["reference_coverage_pct"]))<0.5 for r in rows)

def test_crop_excludes_green_frame(tmp_path):
    file=tmp_path/"tray.png"
    scene=Image.new("RGB",(12,12),"green")
    scene.paste((20,40,60),(1,1,11,11))
    scene.paste((40,140,20),(1,1,6,11))
    scene.save(file)
    run=subprocess.check_output([sys.executable,str(Path(__file__).with_name("prototype.py")),
        "measure",str(file),"--box","1","1","11","11"],text=True)
    assert list(csv.DictReader(run.splitlines()))[0]["estimated_coverage_pct"]=="50.0"

@pytest.mark.parametrize("colour,flag",[("white","glare"),("black","dark")])
def test_unusable_light(tmp_path,colour,flag):
    file=tmp_path/"light.png"
    Image.new("RGB",(20,20),colour).save(file)
    assert measure(file)[-1]==flag

def test_bad_crop(tmp_path):
    file=tmp_path/"test.png"
    Image.new("RGB",(12,12),"white").save(file)
    with pytest.raises(ValueError):
        measure(file,(-1,0,4,9))
