# Unique Indian Traffic Sign Detector (YOLOv8)

End-to-end project to **detect Indian traffic signs uniquely** (per sign type) with YOLOv8.
Includes:
- Ready dataset spec (`datasets/indian_signs.yaml`, `classes.txt`)
- Training script (`src/train.py`)
- Real-time webcam detector with **speech announcements** and cooldown (`src/detect_realtime.py`)
- Deterministic class mapping & messages (`src/messages.py`)

## 1) Setup
```bash
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
# macOS/Linux
# source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Prepare dataset
Create folders like:
```
datasets/indian_signs/
  images/train/*.jpg|png
  images/val/*.jpg|png
  labels/train/*.txt
  labels/val/*.txt
  classes.txt
```
Labels are YOLO format per line:
```
<class_id> <cx> <cy> <w> <h>   # all normalized 0..1
```

## 3) Train
```bash
python src/train.py --epochs 80 --img 640 --batch 16 --device 0  # device=cpu for CPU
```

## 4) Validate / batch predict
```bash
yolo task=detect mode=predict model=runs/detect/train/weights/best.pt source=datasets/indian_signs/images/val conf=0.25
```

## 5) Real-time demo + announcements
```bash
python src/detect_realtime.py --model runs/detect/train/weights/best.pt --device 0 --conf 0.35 --img 640 --cooldown 8
```

> Tip: If you only have the COCO model (e.g., `yolov8n.pt`), you'll detect *Stop sign* only. Train once to get all 14 Indian classes.

## Notes
- Adjust `--img` to 832 if signs are small.
- Keep names in `classes.txt`, YAML, and `messages.py` **identical**.
