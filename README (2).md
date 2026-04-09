# Lab: Remote IoT Video Streaming with ngrok

## System Overview
A local video streaming system exposed to the internet using ngrok, allowing live webcam access from anywhere over the internet.

```
Webcam → Flask Server (localhost:5000) → ngrok Tunnel → Public URL → Remote Browser
```

## Working Method
This lab was completed on a single laptop. The same machine acted as both the camera node and the local server. ngrok was used to expose the local Flask server to the internet.

- **Camera Node:** `192.168.1.103` (local WiFi IP)
- **Local Stream:** `http://127.0.0.1:5000`
- **Public URL:** `https://coral-unsmooth-diner.ngrok-free.app` (temporary — changes each session)
- **ngrok Region:** Europe (eu)

## Folder Structure
```
iot_yolo_lab/
    app.py
    ngrok.exe
```

## How It Works
1. `app.py` opens the webcam and starts a Flask server on port `5000`
2. ngrok creates a secure tunnel from the public internet to `localhost:5000`
3. Anyone with the ngrok URL can access the live stream in a browser
4. The stream is accessible outside the local WiFi network

## How to Run

**Step 1 — Start the Flask stream:**
```
python app.py
```

**Step 2 — In a second terminal, start ngrok:**
```
.\ngrok http 5000
```

**Step 3 — Copy the public URL from ngrok output and open it in any browser:**
```
https://<your-ngrok-url>.ngrok-free.app
```

## Results
- Flask server started successfully on `0.0.0.0:5000`
- ngrok tunnel created and public URL generated
- Live stream was accessible from the browser via the public URL
- Stream was verified on an external device outside the local WiFi network

## Screenshots
### ngrok Running
![ngrok Terminal](screenshot_ngrok.png)

### Stream in Browser via Public URL
![Browser Stream](screenshot_browser.png)

### Stream on Phone (External Access)
![Phone Stream](screenshot_phone.png)

## Security Discussion
Anyone with the ngrok URL can access the camera stream. In a real IoT system, this must be secured with:
- **Authentication** — require login before accessing the stream
- **Encryption** — ngrok already uses HTTPS, but the Flask app itself should also be secured
- **Access Control** — whitelist specific users or IP addresses

## Important Notes
- The ngrok URL changes every time ngrok is restarted (free plan)
- Both `app.py` and ngrok must be running at the same time
- Do not close either terminal while testing

## What This Lab Teaches
- How to expose a local IoT server to the internet
- How tunneling tools like ngrok work
- How remote monitoring systems provide external access
- Similar to real systems: smart home cameras, remote dashboards, cloud-connected IoT devices
