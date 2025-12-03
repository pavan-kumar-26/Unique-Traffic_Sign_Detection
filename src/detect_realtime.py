import argparse, time
from collections import defaultdict
import cv2
from ultralytics import YOLO
from messages import message_for
from speak import SpeechEngine
from pathlib import Path

DEFAULT_ALLOWED = [
    "Stop","No Entry","No Parking","SpeedLimit20","SpeedLimit30","SpeedLimit40",
    "SpeedLimit50","SpeedLimit60","SpeedLimit80","Sharp Turn Left","Sharp Turn Right",
    "Pedestrian Crossing","Give Way","School Ahead"
]

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', type=str, required=True, help='Path to trained weights .pt')
    ap.add_argument('--device', type=str, default='cpu')
    ap.add_argument('--img', type=int, default=640)
    ap.add_argument('--conf', type=float, default=0.35)
    ap.add_argument('--camera', type=int, default=0)
    ap.add_argument('--show', action='store_true')
    ap.add_argument('--cooldown', type=float, default=8.0, help='Seconds before re-announcing same track')
    ap.add_argument('--allowed', type=str, default=",".join(DEFAULT_ALLOWED))
    return ap.parse_args()

def main():
    args = parse_args()
    allowed = set([s.strip() for s in args.allowed.split(",") if s.strip()])

    # Load YOLO model
    model = YOLO(args.model)

    # ---- override class names at runtime, if provided ----
    names_path = Path("datasets/indian_signs/classes_corrected.txt")
    if names_path.exists():
        with names_path.open("r", encoding="utf-8") as f:
            new_names = [ln.strip() for ln in f if ln.strip()]
        try:
            current = model.model.names
            fixed = {}
            for i in range(len(current)):
                fixed[i] = new_names[i] if i < len(new_names) else (
                    current[i] if isinstance(current, dict) else str(i))
            model.model.names = fixed
            print(f"[INFO] Overrode class names from {names_path} (count={len(new_names)})")
        except Exception as e:
            print(f"[WARN] Could not override names: {e}")
    # -----------------------------------------------------

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        raise SystemExit("Cannot open webcam")

    sp = SpeechEngine()
    last_spoken = defaultdict(lambda: 0.0)  # class_name -> last_time

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        results = model.predict(source=frame, imgsz=args.img, conf=args.conf,
                                device=args.device, verbose=False)
        r = results[0]
        names = r.names

        # Draw & announce
        if r.boxes is not None and len(r.boxes) > 0:
            for b in r.boxes:
                cls_id = int(b.cls[0].item())
                name = names.get(cls_id, str(cls_id))
                if allowed and name not in allowed:
                    continue

                xyxy = b.xyxy[0].tolist()
                conf = float(b.conf[0].item()) if b.conf is not None else 0.0
                x1, y1, x2, y2 = map(int, xyxy)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, f"{name} {conf:.2f}",
                            (x1, max(20, y1-6)), cv2.FONT_HERSHEY_SIMPLEX,
                            0.55, (0, 255, 0), 2)

                now = time.time()
                if now - last_spoken[name] >= args.cooldown:
                    sp.say(message_for(name))
                    last_spoken[name] = now

        if args.show:
            cv2.imshow("Traffic Sign Detector", frame)
            if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
                break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
