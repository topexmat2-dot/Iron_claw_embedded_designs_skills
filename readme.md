# 🔧 Embedded Systems Project Generator

A command-line tool that instantly generates complete embedded systems project guides — including hardware equipment lists, wiring instructions, ready-to-upload Arduino code, and troubleshooting tips.

No API keys. No internet required. Just Python.

---

## ✨ What It Does

| Feature | Description |
|---------|-------------|
| 📦 Equipment List | Every component with voltage, interface, and estimated cost |
| 🔌 Wiring Guide | Step-by-step connection instructions for each pin |
| 💻 Complete Code | Full Arduino sketch ready to copy into Arduino IDE |
| 🛠 Troubleshooting | Common problems and how to fix them |
| 💾 Save to File | Export any report to a `.txt` file |

---

## 📁 File Structure

```
embedded-systems-skill/
├── SKILL.md                    # Skill definition for AI agents
├── README.md                   # This file
├── requirements.txt            # Python dependencies (none required)
├── .gitignore                  # Git ignore rules
├── embedded_systems_guide.py   # Main Python script
└── equipment_database.json     # Component database with prices and specs
```

---

## 🚀 Quick Start

### 1. Clone or download

```bash
git clone https://github.com/YOUR_USERNAME/embedded-systems-skill.git
cd embedded-systems-skill
```

### 2. Run the script

```bash
# See all available projects
python embedded_systems_guide.py list

# Generate a complete guide for any project
python embedded_systems_guide.py temperature_monitor
python embedded_systems_guide.py motion_alarm
python embedded_systems_guide.py smart_home
python embedded_systems_guide.py weather_station
python embedded_systems_guide.py robot_arm
python embedded_systems_guide.py distance_sensor
python embedded_systems_guide.py gas_detector
python embedded_systems_guide.py rfid_access

# Save the output to a text file
python embedded_systems_guide.py weather_station --save
```

---

## 📋 Available Projects

| Project Key | Title | Difficulty | Time |
|-------------|-------|------------|------|
| `temperature_monitor` | Temperature & Humidity Monitor | 🟢 Beginner | 2–3 hrs |
| `motion_alarm` | PIR Motion Alarm System | 🟢 Beginner | 1–2 hrs |
| `distance_sensor` | Ultrasonic Distance Meter | 🟢 Beginner | 1–2 hrs |
| `gas_detector` | Gas & Smoke Detector | 🟢 Beginner | 2–3 hrs |
| `smart_home` | Smart Home Light Controller | 🟡 Intermediate | 4–6 hrs |
| `weather_station` | IoT Weather Station | 🟡 Intermediate | 5–8 hrs |
| `rfid_access` | RFID Access Control System | 🟡 Intermediate | 4–6 hrs |
| `robot_arm` | 4-DOF Robot Arm Controller | 🔴 Advanced | 8–12 hrs |

---

## 🛒 Example Equipment List Output

Running `python embedded_systems_guide.py temperature_monitor` shows:

```
📦 EQUIPMENT LIST
==================================================
  • DHT22 Temperature & Humidity Sensor
    Voltage: 3.3-5V  |  Interface: digital
    More accurate temperature and humidity sensor
    Approx. cost: $5.00

  • Arduino Uno R3
    Voltage: 5V  |  Interface: USB
    Most popular Arduino board, ATmega328P
    Approx. cost: $25.00

  • 16x2 LCD Display with I2C
    ...

--------------------------------------------------
  Estimated Total Cost: $47.00
```

---

## ⚡ Example Code Output

Each project outputs a complete, commented Arduino sketch:

```cpp
// Temperature & Humidity Monitor
#include <DHT.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

#define DHTPIN 2
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() { ... }
void loop()  { ... }
```

---

## 🔌 Wiring Example Output

```
WIRING INSTRUCTIONS — Temperature & Humidity Monitor
=====================================================
DHT22 Sensor → Arduino Uno
  VCC  → 5V
  GND  → GND
  DATA → Pin 2  (with 10kΩ pull-up resistor to 5V)

LCD 16x2 I2C → Arduino Uno
  VCC  → 5V
  GND  → GND
  SDA  → A4
  SCL  → A5
```

---

## ⚙️ Requirements

- Python 3.7 or higher
- No external libraries needed
- Arduino IDE (to upload generated sketches to your board)

---

## 📦 Arduino Libraries to Install

Depending on your project, install these via **Arduino IDE → Sketch → Include Library → Manage Libraries**:

| Library | Projects |
|---------|----------|
| DHT sensor library (Adafruit) | temperature_monitor, weather_station |
| LiquidCrystal_I2C | temperature_monitor, distance_sensor, weather_station, rfid_access |
| Adafruit BMP280 | weather_station |
| MFRC522 | rfid_access |
| Servo (built-in) | robot_arm |
| WiFi / WebServer (built-in ESP32) | smart_home, weather_station |

---

## 🛠 Troubleshooting

**Script not running**
```bash
python --version   # must be 3.7+
python3 embedded_systems_guide.py list   # try python3 on Linux/macOS
```

**equipment_database.json not found**
Make sure `equipment_database.json` is in the same folder as `embedded_systems_guide.py`.

**Arduino board not detected**
- Use a data USB cable (not a charge-only cable)
- Install the CH340 driver for clone boards (search "CH340 driver download")

---

## 🤝 Contributing

To add a new project:
1. Add component IDs to `_load_project_templates()` in `embedded_systems_guide.py`
2. Add a `_code_<project_key>()` method with the Arduino sketch
3. Add a wiring entry in `generate_build_instructions()`
4. Add components to `equipment_database.json` if needed

---

## ⚠️ Disclaimer

Cost estimates are approximate and based on typical online marketplace prices. Actual prices vary by supplier and region. Always verify wiring against your specific component datasheets. High-voltage relay projects should only be attempted by qualified individuals.

---

## 📜 License

MIT License — free to use, modify, and distribute.