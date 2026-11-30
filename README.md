# VIT Attendance Manager

A Python CLI tool built to track Theory and Practical attendance across any number of subjects against VIT's mandatory 75% attendance requirement.

## Features
- **Dynamic Subject Count:** Tracks any number of courses ('n') in a single run.
- **Separate Theory & Practical Tracking:** Calculates attendance independently for Theory and Practical components.
- **Bunkable & Recovery Calculator:** Shows how many classes you can safely miss above 75%, or how many consecutive classes you must attend to reach 75%.
- **Zero-Class Handling:** Safely handles subjects with no theory or practical classes conducted yet.

## How to Run
```bash
python3 VIT-Attendance-Manager.py
```

## Future Scope
- **Web version:** Move this out of the terminal and build a simple website with a cleaner UI and visual attendance bars.
- **First-year presets:** Preload the common VIT first-year subjects so freshers don't have to type every course name from scratch.
- **Save progress:** Store past numbers locally so you only have to enter new classes instead of re-entering everything every time.