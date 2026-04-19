import cv2
from ultralytics import YOLO
import pandas as pd
import tempfile
import os

class PlayerTracker:
    def __init__(self, model_path='yolov8n.pt'):
        """
        Initialize the PlayerTracker with a YOLO model.
        """
        self.model = YOLO(model_path)

    def process_video(self, video_path, confidence=0.5, progress_callback=None, frame_skip=2):
        """
        Process the video to detect and track players.
        
        Args:
            video_path: Path to the input video.
            confidence: Detection confidence threshold.
            progress_callback: Optional callback(current, total) for progress UI.
            frame_skip: Process every Nth frame (default=2 = process every 2nd frame).
                        Higher values = faster but less smooth output.
        
        Returns: (output_path, DataFrame of detection stats)
        """
        cap = cv2.VideoCapture(video_path)

        # Get video properties
        original_width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        original_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps             = cap.get(cv2.CAP_PROP_FPS) or 30.0
        total_frames    = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total_frames <= 0:
            total_frames = 1  # Prevent division by zero

        # Clamp output FPS to preserve perceived playback speed when skipping frames.
        # The output video will have fewer frames but the same duration.
        output_fps = max(fps / frame_skip, 5.0)  # never go below 5 fps

        # Downscale for performance – 480p is plenty for detection
        target_width = 480
        if original_width > target_width:
            scale_ratio = target_width / original_width
            width  = target_width
            height = int(original_height * scale_ratio)
            # Make height even (required by some codecs)
            height = height if height % 2 == 0 else height - 1
        else:
            width  = original_width
            height = original_height

        # Create a temporary file for the output video
        temp_output = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
        output_path = temp_output.name
        temp_output.close()

        # Use avc1 (H.264) for best browser compatibility and smallest file size.
        # Fall back to mp4v if avc1 is not available on this system.
        fourcc = cv2.VideoWriter_fourcc(*'avc1')
        out = cv2.VideoWriter(output_path, fourcc, output_fps, (width, height))
        if not out.isOpened():
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, output_fps, (width, height))

        stats       = []
        frame_index = 0   # absolute frame counter (every frame read from cap)
        written     = 0   # frames actually written to output

        # Throttle progress callbacks: only update every ~2% to reduce overhead
        update_every = max(1, total_frames // 50)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame_index += 1

            # --- Frame skipping: skip frames we don't need to analyse ---
            if (frame_index % frame_skip) != 0:
                continue

            # Downscale if needed
            if width != original_width or height != original_height:
                frame = cv2.resize(frame, (width, height), interpolation=cv2.INTER_LINEAR)

            # --- YOLO inference ---
            results = self.model.track(
                frame,
                persist=True,
                conf=confidence,
                classes=[0],   # class 0 = person
                verbose=False,
                imgsz=width    # match inference size to our downscaled frame
            )

            # Annotate frame
            annotated_frame = results[0].plot()
            out.write(annotated_frame)
            written += 1

            # Collect stats
            if results[0].boxes is not None and results[0].boxes.id is not None:
                boxes     = results[0].boxes.xywh.cpu()
                track_ids = results[0].boxes.id.int().cpu().tolist()

                for box, track_id in zip(boxes, track_ids):
                    stats.append({
                        'Frame':    frame_index,
                        'Track ID': track_id,
                        'x':        float(box[0]),
                        'y':        float(box[1]),
                        'w':        float(box[2]),
                        'h':        float(box[3])
                    })

            # Progress update (throttled)
            if progress_callback and (frame_index % update_every == 0 or frame_index == total_frames):
                progress_callback(frame_index, total_frames)

        cap.release()
        out.release()

        return output_path, pd.DataFrame(stats)


# Singleton instance or helper function if needed
def get_tracker():
    return PlayerTracker()
