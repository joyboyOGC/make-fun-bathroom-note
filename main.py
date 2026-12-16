#!/usr/bin/env python3
import os

note = "Brush your teeth or the gremlins win again. Also, I ate the last cookie. Love you."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(note)
