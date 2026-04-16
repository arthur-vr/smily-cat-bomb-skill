"""Spawn a swarm of animated GIF windows that bounce across the screen."""
from __future__ import annotations

import argparse
import glob
import math
import os
import random
import sys
import time
import tkinter as tk

from PIL import Image, ImageSequence, ImageTk


def find_default_gif() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(os.path.dirname(here), "assets")
    candidates = sorted(glob.glob(os.path.join(assets, "*.gif")))
    if not candidates:
        raise FileNotFoundError(
            f"No .gif files found in {assets}. Add one (e.g. smiley-cat-bomb.gif) "
            f"or pass --gif PATH."
        )
    preferred = os.path.join(assets, "smiley-cat-bomb.gif")
    return preferred if preferred in candidates else candidates[0]


def load_frames(gif_path: str, scale: float) -> tuple[list, int, int]:
    img = Image.open(gif_path)
    frames = []
    for frame in ImageSequence.Iterator(img):
        rgba = frame.convert("RGBA")
        if scale != 1.0:
            w = max(1, int(rgba.width * scale))
            h = max(1, int(rgba.height * scale))
            rgba = rgba.resize((w, h), Image.LANCZOS)
        frames.append(rgba)
    return frames, frames[0].width, frames[0].height


class FlyingGif:
    def __init__(self, master: tk.Tk, gif_path: str, screen_w: int, screen_h: int):
        scale = random.uniform(0.7, 1.4)
        pil_frames, self.w, self.h = load_frames(gif_path, scale)

        self.win = tk.Toplevel(master)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)

        bg = "white"
        if sys.platform == "win32":
            self.win.wm_attributes("-transparentcolor", "white")
        elif sys.platform == "darwin":
            try:
                self.win.wm_attributes("-transparent", True)
                bg = "systemTransparent"
            except tk.TclError:
                self.win.wm_attributes("-alpha", 0.9)
        else:
            self.win.wm_attributes("-alpha", 0.9)

        self.frames = [ImageTk.PhotoImage(f) for f in pil_frames]
        self.frame_idx = 0

        self.canvas = tk.Canvas(
            self.win, width=self.w, height=self.h, bg=bg, highlightthickness=0
        )
        self.canvas.pack()
        self.img_id = self.canvas.create_image(
            self.w // 2, self.h // 2, image=self.frames[0]
        )

        self.screen_w = screen_w
        self.screen_h = screen_h
        self.x = float(random.randint(0, max(1, screen_w - self.w)))
        self.y = float(random.randint(0, max(1, screen_h - self.h)))
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(10.0, 22.0)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.win.geometry(f"+{int(self.x)}+{int(self.y)}")

    def step(self) -> None:
        self.x += self.vx
        self.y += self.vy
        if self.x <= 0:
            self.x = 0
            self.vx = abs(self.vx)
        elif self.x >= self.screen_w - self.w:
            self.x = self.screen_w - self.w
            self.vx = -abs(self.vx)
        if self.y <= 0:
            self.y = 0
            self.vy = abs(self.vy)
        elif self.y >= self.screen_h - self.h:
            self.y = self.screen_h - self.h
            self.vy = -abs(self.vy)
        self.win.geometry(f"+{int(self.x)}+{int(self.y)}")
        self.frame_idx = (self.frame_idx + 1) % len(self.frames)
        self.canvas.itemconfig(self.img_id, image=self.frames[self.frame_idx])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=15, help="Number of GIFs to spawn.")
    parser.add_argument("--duration", type=float, default=8.0, help="Seconds to run.")
    parser.add_argument("--gif", type=str, default=None, help="Path to a .gif file.")
    parser.add_argument("--fps", type=int, default=25, help="Animation frames/second.")
    args = parser.parse_args()

    gif_path = args.gif or find_default_gif()

    root = tk.Tk()
    root.withdraw()
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    swarm = [FlyingGif(root, gif_path, screen_w, screen_h) for _ in range(args.count)]

    interval_ms = max(10, int(1000 / max(1, args.fps)))
    start = time.time()

    def tick() -> None:
        for g in swarm:
            g.step()
        if time.time() - start < args.duration:
            root.after(interval_ms, tick)
        else:
            root.destroy()

    root.after(0, tick)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        try:
            root.destroy()
        except tk.TclError:
            pass


if __name__ == "__main__":
    main()
