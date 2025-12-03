import argparse
from ultralytics import YOLO

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='yolov8n.pt', help='Base model to finetune')
    ap.add_argument('--data', default='datasets/indian_signs.yaml', help='Dataset YAML')
    ap.add_argument('--epochs', type=int, default=80)
    ap.add_argument('--img', type=int, default=640)
    ap.add_argument('--batch', type=int, default=16)
    ap.add_argument('--device', default='cpu', help='cpu or GPU id like 0')
    ap.add_argument('--patience', type=int, default=20)
    ap.add_argument('--project', default='runs/detect', help='Ultralytics project dir')
    ap.add_argument('--name', default='train', help='Run name')
    return ap.parse_args()

def main():
    args = parse_args()
    model = YOLO(args.model)
    model.train(
        data=args.data,
        epochs=args.epochs,
        imgsz=args.img,
        batch=args.batch,
        device=args.device,
        patience=args.patience,
        project=args.project,
        name=args.name,
        pretrained=True,
        optimizer='auto',
        cos_lr=True,
        lr0=0.01,
        weight_decay=0.0005,
        mosaic=1.0,
        hsv_h=0.015, hsv_s=0.7, hsv_v=0.4,
        translate=0.1, scale=0.5, shear=0.0, flipud=0.0, fliplr=0.5
    )
    print("Training done. Best weights are under runs/detect/train/weights/best.pt")

if __name__ == "__main__":
    main()
