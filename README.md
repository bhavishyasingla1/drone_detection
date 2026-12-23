# Drone Detection with YOLOv8

**Find drones in a live webcam feed or a video file.** A YOLOv8 model trained on drone photos draws a green box around each drone and shows how sure it is.

![A drone in the sky with a green box around it and a score of 0.84](docs/screenshots/video-detection.jpg)

## What you get

- Live detection from your webcam
- Detection on any video, with the result saved as a new video
- A trained model in the repo, so you can start right away
- The training script, to train it on your own photos

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/bhavishyasingla1/drone_detection.git
cd drone_detection
pip install -r requirements.txt
```

**Webcam:**

```bash
python predict_webcam.py
```

**Video file:**

```bash
python predict_video.py drone.mp4 --output result.mp4
```

Press `q` in the video window to stop.

## Files

| File | What it does |
|---|---|
| `predict_webcam.py` | Finds drones in your webcam feed |
| `predict_video.py` | Finds drones in a video and saves the result |
| `main.py` | Trains the model |
| `yolov8n_trained.pt` | The trained model |
| `data.yaml` | Tells the training script where the photos are |
| `drone.mp4`, `output_video.mp4` | Sample video, and a recording of the result |

## Train it yourself

1. Download the [YOLO Drone Detection Dataset](https://www.kaggle.com/datasets/muki2003/yolo-drone-detection-dataset) from Kaggle.
2. Unzip it into a folder called `drone_dataset` inside this project.
3. Run `python main.py`. It trains for 50 rounds and saves `yolov8n_trained.pt`.

## Limits

- It knows one thing: drones. Birds or planes can sometimes confuse it.
- Without a graphics card, live video can be slow.

Want it in the browser? See the [web app version](https://github.com/bhavishyasingla1/drone_detection_webapp).

## Thanks

[Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics), [OpenCV](https://opencv.org/) and the Kaggle dataset above.

## License

[MIT](LICENSE)

---

Made by [Bhavishya Singla](https://bhavishyasingla.com). I build things with AI and show you how. [GitHub](https://github.com/bhavishyasingla1) · [LinkedIn](https://www.linkedin.com/in/bhavishyasingla1/)
