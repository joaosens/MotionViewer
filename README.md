# MotionViewer

MotionViewer is a computer vision utility designed to extract high-precision motion and easing curves from video references. Leveraging OpenCV's Channel and Spatial Reliability Tracker (CSRT), the tool tracks target object centroids frame-by-frame and exports mathematically normalized spatial and temporal telemetry ($0.0$ to $1.0$). The resulting datasets are formatted for direct integration into programmatic animation pipelines, motion graphics engines (GSAP, Remotion), and AI video synthesis workflows.

## System Architecture & Pipeline

```
+-------------------------+
| Video Input (GUI Picker)|
+------------+------------+
             |
             v
+-------------------------+
| Frame Capture & ROI     |
| (cv2.selectROI)         |
+------------+------------+
             |
             v
+-------------------------+
| CSRT Tracking Loop      |
| Centroid Computation    |
+------------+------------+
             |
             v
+-------------------------+
| Min-Max Normalization   |
| [t, x, y] -> [0.0, 1.0] |
+------------+------------+
             |
     +-------+-------+
     |               |
     v               v
+---------+     +---------+
|  JSON   |     | Visual  |
| Dataset |     | Plot    |
+---------+     +---------+
```

1. **Ingestion & ROI Initialization**: A native Tkinter file dialog handles video stream ingestion across common containers (`.mp4`, `.mov`, `.avi`, `.mkv`, `.webm`). The operator defines an initial Region of Interest (ROI) via a discrete OpenCV window.
2. **Visual Tracking (CSRT)**: The tracking kernel initializes a Channel and Spatial Reliability Tracking model, maintaining lock on the target centroid through scale variations, deformation, and background interference.
3. **Coordinate Normalization**: Raw pixel space $(x, y)$ and discrete frame timestamps are mapped to unit intervals $[0.0, 1.0]$. This makes the motion profile agnostic to source resolution and frame rate.
4. **Dual Serialization**:
   - `motion_curve.json`: Lightweight payload containing discrete normalized keyframes for Bézier approximation or runtime interpolation.
   - `curva_movimento.png`: Dual-axis temporal line chart generated via Matplotlib for trajectory validation.

## Tech Stack

- **Core Runtime**: Python 3.10+
- **Computer Vision**: OpenCV (`cv2`) — CSRT Tracker, ROI selection, frame extraction
- **GUI**: Tkinter (`filedialog`) — Native OS file system integration
- **Plotting & Visualization**: Matplotlib — Multi-channel motion curves
- **Output Standards**: JSON (schema-ready keyframe trajectories), PNG

## Target Integrations

- **Programmatic Motion Graphics**: Inject extracted easing data into GSAP timelines, Framer Motion transitions, or Remotion React compositions.
- **Video FX & Compositing**: Guide programmatic camera-shake or spatial transitions in MoviePy and FFmpeg filter graphs.
- **Generative AI Workflows**: Supply realistic motion priors and displacement trajectories to diffusion-based camera and object-control pipelines.

## Installation & Usage

### Prerequisites

- Python 3.10 or higher
- Display server with graphical support (X11, Wayland, macOS Quartz, Windows DWM)

### Setup

```bash
# Clone repository
git clone https://github.com/your-username/MotionViewer.git
cd MotionViewer

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install opencv-contrib-python matplotlib
```

### Execution

```bash
python motion_viewer.py
```

1. Select the reference video from the native file dialog.
2. When the first frame loads, click and drag to draw a bounding box around the target object.
3. Press `ENTER` or `SPACE` to initialize tracking.
4. Output files (`motion_curve.json` and `curva_movimento.png`) will be generated in the root directory upon completion.