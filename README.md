# 🔋 Battery Monitor

A Python-based Battery Monitor that continuously tracks your laptop's battery status and provides smart notifications when it's time to charge or unplug the charger. The application helps maintain healthy charging habits and extend battery lifespan.

---

## ✨ Features

- 🔋 Real-time battery monitoring
- ⚡ Detects charging and discharging status
- 📊 Displays current battery percentage
- ⏳ Shows estimated remaining battery time
- 🔔 Low battery notifications
- 🚨 Critical battery alerts
- ✅ Charging completion reminder
- 🔌 Suggests unplugging after reaching the charging threshold
- 🖥️ Cross-platform support (Windows, Linux, macOS)

---

## 🛠️ Technologies Used

- Python
- psutil
- win10toast (Windows notifications)
- subprocess
- platform
- datetime

---

## 📂 Project Structure

```
Battery-Monitor/
│── battery_monitor.py
│── README.md
```

---

## 📦 Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/Battery-Monitor.git
cd Battery-Monitor
```

2. Install dependencies

```bash
pip install psutil
pip install win10toast
```

---

## ▶️ Run the Application

```bash
python battery_monitor.py
```

---

## ⚙️ Configuration

You can customize the battery thresholds:

```python
monitor = BatteryMonitor(
    low_threshold=20,
    high_threshold=80
)
```

- **Low Threshold:** Reminder to plug in the charger.
- **High Threshold:** Reminder to unplug the charger.



🔔 Notification Triggers

| Battery Status | Notification |
|---------------|--------------|
| ≤ 20% | Low Battery Warning |
| ≤ 10% | Critical Battery Alert |
| ≥ 80% (Charging) | Unplug Charger Reminder |
| ≥ 95% (Charging) | Battery Fully Charged |



 🌟 Future Improvements

- Battery health tracking
- GUI using Tkinter or PyQt
- System tray integration
- Battery usage analytics
- Email/Desktop notifications
- Auto-start on system boot
- Battery usage history and graphs


## 📜 License

This project is open-source and available under the MIT License.


## 👨‍💻 Author

**Arya Singh**

If you found this project useful, feel free to ⭐ the repository and connect with me on LinkedIn.
