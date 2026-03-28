# 🔋 Battery Monitor & Alert System (Python)
A lightweight Python automation tool that monitors your system's battery status and sends notifications when the battery is fully charged.

---

## 🚀 Overview

This project continuously monitors your device’s battery level and alerts you when it reaches a defined threshold (e.g., 95%) while still plugged in.

The goal is to help:
- Prevent overcharging
- Improve battery lifespan
- Automate a simple but useful daily task

---

## ⚙️ Features

- Real-time battery monitoring
- Customizable alert threshold
- Desktop notifications
- Sound alert when battery is full
- Lightweight and runs continuously in the background

---

## 🛠️ Tech Stack

- Python
- psutil (battery information)
- plyer (desktop notifications)
- winsound (audio alerts – Windows)

---

## 📂 Project Structure
```
battery-monitor
│
├── Battery.py
├── README.md
└── requirements.txt
```
---

## 🔧 Installation

1. Clone the repository:

```bash
git clone https://github.com/AyoAdeyemo/battery-monitor.git
cd battery-monitor
```
2. Install dependencies
```bash
pip install psutil plyer
```
# ▶️ How to Run the Project

## Run the Python script:
```bash
python Battery.py
```
The script will:

1. Check the battery status every minute
2. Detect when the battery level reaches the alert threshold
3. Send a notification
4. Play a sound alert
# ⚡ Configuration

## You can change the alert level inside the code:
```bash

ALERT_LEVEL = 95
```
# 📊 Example Output

## Terminal output while the script is running:
```
Battery: 82% | Plugged in: True
Battery: 90% | Plugged in: True
Battery: 95% | Plugged in: True
```
Notification message:

Battery Full
Please unplug your charger.
# 💡 Possible Improvements

## Future upgrades for this project could include:

- Battery usage data logging
- Data visualization dashboard
- Cross-platform sound support (Mac/Linux)
- Background startup service
- Mobile notifications
- Machine learning battery usage prediction
# 🎯 Learning Outcomes

## Through this project, I practiced:

- Python automation
- System monitoring
- Working with external libraries
- Writing clean and maintainable scripts
- Creating practical real-world tools
# 👤 Author

### Ayobami Adeyemo
### Data Analyst | Data Science Enthusiast

### GitHub: https://github.com/AyoAdeyemo
# 📄 License

### This project is open-source and available under the MIT License.
# ⭐ If you like this project

### Feel free to star the repository and share feedback!
