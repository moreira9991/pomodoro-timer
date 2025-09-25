## Preview

![Pomodoro Timer Screenshot](pomodoro/assets/screenshot.png)

# Pomodoro Timer (Tkinter)

A simple Pomodoro timer built with Python and Tkinter. It features Work, Short Break, and Long Break cycles, and includes an optional beep sound using pygame (if available).

- The Start button is disabled while a session is running, preventing multiple concurrent countdowns.

- The Pause button toggles between pause and resume, and is disabled until a session starts.

- The beep sound is safe-failed: if pygame or the sound file is missing, the timer still works silently.

## Requirements
- Python 3.10+  
- **Ubuntu/Mint/Debian**: `sudo apt install python3-tk` (Tkinter is part of stdlib but packaged separately)
- Install Python dependencies:
  ```bash
  pip install -r requirements.txt
  ```

## Customization
You can change the background image by replacing `assets/hat.png` with your own PNG file and updating the code in `main.py`:
```python
hat_pic=PhotoImage(file="assets/hat.png")
```

Make sure the new file has a similar size, or adjust the coordinates in `main.py`:

```python
canvas.create_image(100, 112, image=tomato_pic)
```
Increase/decrease the second number (112) to move the image up/down inside the canvas.


## How to Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 make_beep.py
python3 main.py
```

## License
This project is licensed under the [MIT License](LICENSE).