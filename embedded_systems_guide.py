#!/usr/bin/env python3
"""
Embedded Systems Project Generator
Generates equipment lists, code, and build instructions for embedded projects
"""

import json
import sys
from datetime import datetime


class EmbeddedSystemsGuide:
    """Main class for generating embedded systems projects"""

    def __init__(self, db_path="equipment_database.json"):
        """Initialize with equipment database"""
        self.equipment_db = self._load_database(db_path)
        self.project_templates = self._load_project_templates()

    def _load_database(self, db_path):
        """Load equipment database from JSON file"""
        try:
            with open(db_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: Database file '{db_path}' not found")
            sys.exit(1)

    def _load_project_templates(self):
        """Load predefined project templates"""
        return {
            "temperature_monitor": {
                "title": "Temperature & Humidity Monitor",
                "description": "Monitor environmental conditions with real-time display",
                "components": ["arduino_uno", "dht22_temperature_humidity", "lcd_1602_i2c",
                                "breadboard_full", "jumper_wires_mf", "usb_cable_micro"],
                "difficulty": "beginner",
                "estimated_time": "2-3 hours",
                "code_language": "arduino",
            },
            "motion_alarm": {
                "title": "PIR Motion Alarm System",
                "description": "Detect motion and trigger buzzer/LED alert",
                "components": ["arduino_uno", "pir_motion_sensor", "buzzer_active",
                                "led_rgb", "breadboard_full", "jumper_wires_mf", "usb_cable_micro"],
                "difficulty": "beginner",
                "estimated_time": "1-2 hours",
                "code_language": "arduino",
            },
            "smart_home": {
                "title": "Smart Home Light Controller",
                "description": "WiFi-controlled relay for home automation",
                "components": ["esp32_dev", "relay_module_4ch", "jumper_wires_mf",
                                "usb_cable_micro", "resistor_pack"],
                "difficulty": "intermediate",
                "estimated_time": "4-6 hours",
                "code_language": "arduino",
            },
            "weather_station": {
                "title": "IoT Weather Station",
                "description": "Upload temperature, humidity and pressure data to the cloud",
                "components": ["esp32_dev", "dht22_temperature_humidity", "bmp280_pressure",
                                "lcd_1602_i2c", "breadboard_full", "jumper_wires_mf", "usb_cable_micro"],
                "difficulty": "intermediate",
                "estimated_time": "5-8 hours",
                "code_language": "arduino",
            },
            "robot_arm": {
                "title": "Robot Arm Controller",
                "description": "Control a 4-DOF robot arm with potentiometers",
                "components": ["arduino_uno", "servo_motor_mg996r", "servo_motor_sg90",
                                "potentiometer_10k", "breadboard_full", "jumper_wires_mf",
                                "battery_holder_aa4", "usb_cable_micro"],
                "difficulty": "advanced",
                "estimated_time": "8-12 hours",
                "code_language": "arduino",
            },
            "distance_sensor": {
                "title": "Ultrasonic Distance Meter",
                "description": "Measure distance and display on LCD",
                "components": ["arduino_uno", "ultrasonic_hc_sr04", "lcd_1602_i2c",
                                "breadboard_full", "jumper_wires_mf", "usb_cable_micro"],
                "difficulty": "beginner",
                "estimated_time": "1-2 hours",
                "code_language": "arduino",
            },
            "gas_detector": {
                "title": "Gas & Smoke Detector",
                "description": "Detect hazardous gases and trigger an alarm",
                "components": ["arduino_uno", "mq2_gas_sensor", "buzzer_active",
                                "led_rgb", "lcd_1602_i2c", "breadboard_full",
                                "jumper_wires_mf", "resistor_pack", "usb_cable_micro"],
                "difficulty": "beginner",
                "estimated_time": "2-3 hours",
                "code_language": "arduino",
            },
            "rfid_access": {
                "title": "RFID Access Control System",
                "description": "Card-based access control with relay lock",
                "components": ["arduino_uno", "rfid_rc522", "relay_module_4ch",
                                "lcd_1602_i2c", "buzzer_active", "led_rgb",
                                "breadboard_full", "jumper_wires_mf", "usb_cable_micro"],
                "difficulty": "intermediate",
                "estimated_time": "4-6 hours",
                "code_language": "arduino",
            },
        }

    # ── Equipment helpers ──────────────────────────────────────────────────────

    def get_component(self, component_id):
        """Look up a component across all categories in the database."""
        for category in self.equipment_db.values():
            if component_id in category:
                return category[component_id]
        return None

    def calculate_cost(self, component_ids):
        """Return total estimated cost for a list of component IDs."""
        total = 0.0
        for cid in component_ids:
            comp = self.get_component(cid)
            if comp:
                total += comp.get("price_usd", 0)
        return round(total, 2)

    # ── Equipment list ─────────────────────────────────────────────────────────

    def generate_equipment_list(self, component_ids):
        """Return a formatted equipment list string."""
        lines = ["\n📦 EQUIPMENT LIST", "=" * 50]
        total = 0.0
        for cid in component_ids:
            comp = self.get_component(cid)
            if comp:
                price = comp.get("price_usd", 0)
                total += price
                lines.append(
                    f"  • {comp['name']}\n"
                    f"    Voltage: {comp['voltage']}  |  Interface: {comp['interface']}\n"
                    f"    {comp['description']}\n"
                    f"    Approx. cost: ${price:.2f}\n"
                )
            else:
                lines.append(f"  • [Unknown component: {cid}]\n")
        lines.append("-" * 50)
        lines.append(f"  Estimated Total Cost: ${total:.2f}\n")
        return "\n".join(lines)

    # ── Code generators ────────────────────────────────────────────────────────

    def generate_code(self, project_key):
        """Return Arduino/Python code for a given project template."""
        generators = {
            "temperature_monitor": self._code_temperature_monitor,
            "motion_alarm":        self._code_motion_alarm,
            "smart_home":          self._code_smart_home,
            "weather_station":     self._code_weather_station,
            "robot_arm":           self._code_robot_arm,
            "distance_sensor":     self._code_distance_sensor,
            "gas_detector":        self._code_gas_detector,
            "rfid_access":         self._code_rfid_access,
        }
        fn = generators.get(project_key)
        if fn:
            return fn()
        return "// No code template available for this project.\n"

    def _code_temperature_monitor(self):
        return '''\
// Temperature & Humidity Monitor
// Libraries required: DHT sensor library, LiquidCrystal_I2C
// Install via Arduino IDE > Sketch > Include Library > Manage Libraries

#include <DHT.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

#define DHTPIN 2
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
    Serial.begin(9600);
    dht.begin();
    lcd.init();
    lcd.backlight();
    lcd.setCursor(0, 0);
    lcd.print("Temp & Humidity");
    delay(2000);
    lcd.clear();
}

void loop() {
    float humidity    = dht.readHumidity();
    float temperature = dht.readTemperature();

    if (isnan(humidity) || isnan(temperature)) {
        Serial.println("Failed to read from DHT sensor!");
        lcd.setCursor(0, 0);
        lcd.print("Sensor Error!   ");
        delay(2000);
        return;
    }

    Serial.print("Temperature: "); Serial.print(temperature); Serial.println(" C");
    Serial.print("Humidity: ");    Serial.print(humidity);    Serial.println(" %");

    lcd.setCursor(0, 0);
    lcd.print("Temp: ");
    lcd.print(temperature, 1);
    lcd.print(" C   ");

    lcd.setCursor(0, 1);
    lcd.print("Hum:  ");
    lcd.print(humidity, 1);
    lcd.print(" %   ");

    delay(2000);
}
'''

    def _code_motion_alarm(self):
        return '''\
// PIR Motion Alarm System
// No extra libraries required

#define PIR_PIN    7
#define BUZZER_PIN 8
#define LED_R      9
#define LED_G      10
#define LED_B      11

bool motionDetected = false;

void setup() {
    Serial.begin(9600);
    pinMode(PIR_PIN,    INPUT);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(LED_R,      OUTPUT);
    pinMode(LED_G,      OUTPUT);
    pinMode(LED_B,      OUTPUT);
    setColor(0, 255, 0);   // green = standby
    Serial.println("Motion alarm ready.");
}

void loop() {
    int motion = digitalRead(PIR_PIN);
    if (motion == HIGH) {
        if (!motionDetected) {
            Serial.println("MOTION DETECTED!");
            motionDetected = true;
        }
        setColor(255, 0, 0);  // red = alert
        tone(BUZZER_PIN, 1000, 500);
        delay(500);
        noTone(BUZZER_PIN);
        delay(500);
    } else {
        motionDetected = false;
        setColor(0, 255, 0);  // green = clear
        noTone(BUZZER_PIN);
    }
    delay(100);
}

void setColor(int r, int g, int b) {
    analogWrite(LED_R, r);
    analogWrite(LED_G, g);
    analogWrite(LED_B, b);
}
'''

    def _code_smart_home(self):
        return '''\
// Smart Home Light Controller (ESP32)
// Libraries: WiFi (built-in), WebServer (built-in)

#include <WiFi.h>
#include <WebServer.h>

const char* ssid     = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

#define RELAY1 26
#define RELAY2 27
#define RELAY3 14
#define RELAY4 12

WebServer server(80);

bool relayState[4] = {false, false, false, false};
int relayPins[4]   = {RELAY1, RELAY2, RELAY3, RELAY4};

String buildHTML() {
    String html = "<!DOCTYPE html><html><head><title>Smart Home</title>"
                  "<meta name='viewport' content='width=device-width,initial-scale=1'>"
                  "<style>body{font-family:Arial;text-align:center;padding:20px;}"
                  "button{padding:15px 30px;margin:10px;font-size:16px;border-radius:8px;"
                  "border:none;cursor:pointer;}"
                  ".on{background:#4CAF50;color:white;}.off{background:#f44336;color:white;}"
                  "</style></head><body><h1>Smart Home Controller</h1>";
    for (int i = 0; i < 4; i++) {
        html += "<p><b>Relay " + String(i + 1) + ":</b> ";
        html += relayState[i] ? "ON" : "OFF";
        html += " <a href='/toggle?r=" + String(i) + "'>"
                "<button class='" + String(relayState[i] ? "on" : "off") + "'>"
                + String(relayState[i] ? "Turn OFF" : "Turn ON") + "</button></a></p>";
    }
    html += "</body></html>";
    return html;
}

void handleRoot()   { server.send(200, "text/html", buildHTML()); }

void handleToggle() {
    if (server.hasArg("r")) {
        int r = server.arg("r").toInt();
        if (r >= 0 && r < 4) {
            relayState[r] = !relayState[r];
            digitalWrite(relayPins[r], relayState[r] ? LOW : HIGH);
        }
    }
    server.sendHeader("Location", "/");
    server.send(302, "text/plain", "");
}

void setup() {
    Serial.begin(115200);
    for (int i = 0; i < 4; i++) {
        pinMode(relayPins[i], OUTPUT);
        digitalWrite(relayPins[i], HIGH);  // relay OFF (active LOW)
    }
    WiFi.begin(ssid, password);
    Serial.print("Connecting to WiFi");
    while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
    Serial.println();
    Serial.print("IP Address: "); Serial.println(WiFi.localIP());
    server.on("/",       handleRoot);
    server.on("/toggle", handleToggle);
    server.begin();
    Serial.println("Web server started.");
}

void loop() {
    server.handleClient();
}
'''

    def _code_weather_station(self):
        return '''\
// IoT Weather Station (ESP32)
// Libraries: DHT, Adafruit BMP280, LiquidCrystal_I2C, WiFi (built-in)

#include <WiFi.h>
#include <DHT.h>
#include <Adafruit_BMP280.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

const char* ssid     = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

#define DHTPIN  4
#define DHTTYPE DHT22

DHT              dht(DHTPIN, DHTTYPE);
Adafruit_BMP280  bmp;
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
    Serial.begin(115200);
    dht.begin();
    lcd.init();
    lcd.backlight();

    if (!bmp.begin(0x76)) {
        Serial.println("BMP280 not found!");
        lcd.print("BMP280 Error");
        while (1) delay(1000);
    }

    WiFi.begin(ssid, password);
    lcd.setCursor(0, 0); lcd.print("Connecting WiFi");
    while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
    Serial.println("\nWiFi connected: " + WiFi.localIP().toString());
    lcd.clear();
    lcd.setCursor(0, 0); lcd.print("WiFi OK");
    delay(1500);
    lcd.clear();
}

void loop() {
    float temp     = dht.readTemperature();
    float humidity = dht.readHumidity();
    float pressure = bmp.readPressure() / 100.0F;

    Serial.printf("Temp: %.1f C  Hum: %.1f%%  Pressure: %.1f hPa\\n",
                  temp, humidity, pressure);

    lcd.setCursor(0, 0);
    lcd.printf("T:%.1fC H:%.1f%%  ", temp, humidity);
    lcd.setCursor(0, 1);
    lcd.printf("P:%.1f hPa      ", pressure);

    delay(5000);
}
'''

    def _code_robot_arm(self):
        return '''\
// 4-DOF Robot Arm Controller
// Library: Servo (built-in with Arduino IDE)

#include <Servo.h>

Servo baseServo, shoulderServo, elbowServo, wristServo;

#define POT_BASE     A0
#define POT_SHOULDER A1
#define POT_ELBOW    A2
#define POT_WRIST    A3

#define SERVO_BASE     3
#define SERVO_SHOULDER 5
#define SERVO_ELBOW    6
#define SERVO_WRIST    9

int smoothAngle(int current, int target, int step = 2) {
    if (abs(current - target) <= step) return target;
    return current + (target > current ? step : -step);
}

void setup() {
    Serial.begin(9600);
    baseServo.attach(SERVO_BASE);
    shoulderServo.attach(SERVO_SHOULDER);
    elbowServo.attach(SERVO_ELBOW);
    wristServo.attach(SERVO_WRIST);
    Serial.println("Robot Arm Controller Ready");
}

int currentAngles[4] = {90, 90, 90, 90};

void loop() {
    int targets[4] = {
        map(analogRead(POT_BASE),     0, 1023, 0, 180),
        map(analogRead(POT_SHOULDER), 0, 1023, 0, 180),
        map(analogRead(POT_ELBOW),    0, 1023, 0, 180),
        map(analogRead(POT_WRIST),    0, 1023, 0, 180),
    };

    currentAngles[0] = smoothAngle(currentAngles[0], targets[0]);
    currentAngles[1] = smoothAngle(currentAngles[1], targets[1]);
    currentAngles[2] = smoothAngle(currentAngles[2], targets[2]);
    currentAngles[3] = smoothAngle(currentAngles[3], targets[3]);

    baseServo.write(currentAngles[0]);
    shoulderServo.write(currentAngles[1]);
    elbowServo.write(currentAngles[2]);
    wristServo.write(currentAngles[3]);

    Serial.printf("Base:%d Shoulder:%d Elbow:%d Wrist:%d\\n",
        currentAngles[0], currentAngles[1], currentAngles[2], currentAngles[3]);

    delay(20);
}
'''

    def _code_distance_sensor(self):
        return '''\
// Ultrasonic Distance Meter
// Library: LiquidCrystal_I2C

#include <Wire.h>
#include <LiquidCrystal_I2C.h>

#define TRIG_PIN 9
#define ECHO_PIN 10

LiquidCrystal_I2C lcd(0x27, 16, 2);

long measureDistance() {
    digitalWrite(TRIG_PIN, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_PIN, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_PIN, LOW);
    long duration = pulseIn(ECHO_PIN, HIGH, 30000);
    return duration * 0.034 / 2;  // cm
}

void setup() {
    Serial.begin(9600);
    pinMode(TRIG_PIN, OUTPUT);
    pinMode(ECHO_PIN, INPUT);
    lcd.init();
    lcd.backlight();
    lcd.setCursor(0, 0);
    lcd.print("Distance Meter");
    delay(2000);
    lcd.clear();
}

void loop() {
    long distance = measureDistance();

    if (distance == 0 || distance > 400) {
        lcd.setCursor(0, 0); lcd.print("Out of range    ");
        lcd.setCursor(0, 1); lcd.print("                ");
        Serial.println("Out of range");
    } else {
        Serial.print("Distance: "); Serial.print(distance); Serial.println(" cm");
        lcd.setCursor(0, 0);
        lcd.print("Distance:       ");
        lcd.setCursor(0, 1);
        lcd.print(String(distance) + " cm         ");
    }
    delay(500);
}
'''

    def _code_gas_detector(self):
        return '''\
// Gas & Smoke Detector
// No extra libraries required

#define MQ2_PIN    A0
#define BUZZER_PIN 8
#define LED_R      9
#define LED_G      10
#define LED_B      11

#define GAS_THRESHOLD 400   // ADC value (tune for your sensor)

void setColor(int r, int g, int b) {
    analogWrite(LED_R, r);
    analogWrite(LED_G, g);
    analogWrite(LED_B, b);
}

void setup() {
    Serial.begin(9600);
    pinMode(MQ2_PIN,    INPUT);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(LED_R,      OUTPUT);
    pinMode(LED_G,      OUTPUT);
    pinMode(LED_B,      OUTPUT);
    Serial.println("Gas detector warming up...");
    setColor(0, 0, 255);  // blue = warming up
    delay(20000);          // MQ2 preheat
    setColor(0, 255, 0);  // green = ready
    Serial.println("Gas detector ready.");
}

void loop() {
    int gasLevel = analogRead(MQ2_PIN);
    Serial.print("Gas level: "); Serial.println(gasLevel);

    if (gasLevel > GAS_THRESHOLD) {
        Serial.println("WARNING: High gas concentration!");
        setColor(255, 0, 0);
        tone(BUZZER_PIN, 2000, 300);
        delay(300);
        noTone(BUZZER_PIN);
        delay(200);
    } else {
        setColor(0, 255, 0);
        noTone(BUZZER_PIN);
    }
    delay(500);
}
'''

    def _code_rfid_access(self):
        return '''\
// RFID Access Control System
// Libraries: MFRC522, LiquidCrystal_I2C

#include <SPI.h>
#include <MFRC522.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

#define SS_PIN  10
#define RST_PIN 9
#define RELAY_PIN 7
#define BUZZER_PIN 6
#define LED_R  3
#define LED_G  4
#define LED_B  5

MFRC522 rfid(SS_PIN, RST_PIN);
LiquidCrystal_I2C lcd(0x27, 16, 2);

// Add your authorised card UIDs here (read them from Serial Monitor first)
String authorisedUIDs[] = {"A1B2C3D4", "11223344"};
int numAuthorised = 2;

void setColor(int r, int g, int b) {
    digitalWrite(LED_R, r); digitalWrite(LED_G, g); digitalWrite(LED_B, b);
}

String getUID() {
    String uid = "";
    for (byte i = 0; i < rfid.uid.size; i++) {
        if (rfid.uid.uidByte[i] < 0x10) uid += "0";
        uid += String(rfid.uid.uidByte[i], HEX);
    }
    uid.toUpperCase();
    return uid;
}

bool isAuthorised(String uid) {
    for (int i = 0; i < numAuthorised; i++) {
        if (uid == authorisedUIDs[i]) return true;
    }
    return false;
}

void grantAccess() {
    lcd.clear(); lcd.setCursor(0, 0); lcd.print("ACCESS GRANTED");
    lcd.setCursor(0, 1); lcd.print("Welcome!");
    setColor(0, 1, 0);
    digitalWrite(RELAY_PIN, LOW);  // unlock
    tone(BUZZER_PIN, 1500, 200);
    delay(3000);
    digitalWrite(RELAY_PIN, HIGH); // lock again
    setColor(0, 0, 0);
}

void denyAccess(String uid) {
    lcd.clear(); lcd.setCursor(0, 0); lcd.print("ACCESS DENIED");
    lcd.setCursor(0, 1); lcd.print(uid);
    setColor(1, 0, 0);
    tone(BUZZER_PIN, 400, 1000);
    delay(2000);
    setColor(0, 0, 0);
}

void setup() {
    Serial.begin(9600);
    SPI.begin();
    rfid.PCD_Init();
    lcd.init(); lcd.backlight();
    pinMode(RELAY_PIN,  OUTPUT); digitalWrite(RELAY_PIN, HIGH);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(LED_R, OUTPUT); pinMode(LED_G, OUTPUT); pinMode(LED_B, OUTPUT);
    lcd.setCursor(0, 0); lcd.print("RFID Access");
    lcd.setCursor(0, 1); lcd.print("Scan card...");
    Serial.println("RFID system ready. Scan a card.");
}

void loop() {
    if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;

    String uid = getUID();
    Serial.print("Card UID: "); Serial.println(uid);

    if (isAuthorised(uid)) {
        grantAccess();
    } else {
        denyAccess(uid);
    }

    rfid.PICC_HaltA();
    rfid.PCD_StopCrypto1();

    lcd.clear(); lcd.setCursor(0, 0); lcd.print("RFID Access");
    lcd.setCursor(0, 1); lcd.print("Scan card...");
}
'''

    # ── Build instructions ─────────────────────────────────────────────────────

    def generate_build_instructions(self, project_key):
        """Return step-by-step wiring and build instructions."""
        instructions = {
            "temperature_monitor": """\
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

BUILD STEPS
-----------
1. Insert Arduino Uno into breadboard or connect via USB.
2. Wire DHT22 as above; add 10kΩ resistor between DATA and VCC.
3. Wire LCD I2C module (4 wires only thanks to I2C).
4. Open Arduino IDE → install DHT library and LiquidCrystal_I2C library.
5. Upload the sketch.
6. Open Serial Monitor at 9600 baud to see readings.
""",
            "motion_alarm": """\
WIRING INSTRUCTIONS — PIR Motion Alarm
=======================================
PIR Sensor → Arduino Uno
  VCC  → 5V
  GND  → GND
  OUT  → Pin 7

Buzzer → Arduino Uno
  +    → Pin 8
  -    → GND

RGB LED → Arduino Uno (use 220Ω resistors on R, G, B legs)
  R    → Pin 9
  G    → Pin 10
  B    → Pin 11
  GND  → GND

BUILD STEPS
-----------
1. Wire PIR sensor; wait 30 s after power-on for it to stabilise.
2. Connect buzzer positive to pin 8.
3. Connect RGB LED through 220Ω resistors.
4. Upload sketch and open Serial Monitor at 9600 baud.
5. Adjust PIR sensitivity and delay potentiometers if needed.
""",
            "smart_home": """\
WIRING INSTRUCTIONS — Smart Home Light Controller (ESP32)
=========================================================
4-Channel Relay Module → ESP32
  VCC  → VIN (5V)
  GND  → GND
  IN1  → GPIO 26
  IN2  → GPIO 27
  IN3  → GPIO 14
  IN4  → GPIO 12

⚠  WARNING: Relay channels connect to MAINS voltage (120V/240V AC).
   If you are not qualified to work with mains, use low-voltage loads only.

BUILD STEPS
-----------
1. Connect relay module to ESP32 as above.
2. Edit the sketch: replace YOUR_WIFI_SSID and YOUR_WIFI_PASSWORD.
3. Install ESP32 board in Arduino IDE (File > Preferences > Board Manager URL).
4. Upload the sketch; open Serial Monitor at 115200 baud.
5. Note the IP address printed; open it in a browser on the same WiFi network.
6. Use the web buttons to toggle each relay.
""",
            "weather_station": """\
WIRING INSTRUCTIONS — IoT Weather Station (ESP32)
==================================================
DHT22 → ESP32
  VCC  → 3.3V
  GND  → GND
  DATA → GPIO 4  (10kΩ pull-up to 3.3V)

BMP280 → ESP32  (I2C)
  VCC  → 3.3V
  GND  → GND
  SDA  → GPIO 21
  SCL  → GPIO 22

LCD 16x2 I2C → ESP32  (shares I2C bus)
  VCC  → 5V (or 3.3V — check your module)
  GND  → GND
  SDA  → GPIO 21
  SCL  → GPIO 22

BUILD STEPS
-----------
1. Wire all three modules as above.
2. Install libraries: DHT, Adafruit BMP280, LiquidCrystal_I2C.
3. Edit WiFi credentials in the sketch.
4. Upload and open Serial Monitor at 115200 baud.
5. Readings update every 5 seconds on the LCD and Serial Monitor.
""",
            "robot_arm": """\
WIRING INSTRUCTIONS — 4-DOF Robot Arm
======================================
Servos → Arduino Uno
  Base servo     → Pin 3  (orange/signal wire)
  Shoulder servo → Pin 5
  Elbow servo    → Pin 6
  Wrist servo    → Pin 9
  All servo VCC  → External 5V supply (do NOT power from Arduino 5V)
  All servo GND  → Common GND with Arduino

Potentiometers → Arduino Uno
  Base pot    → A0 (middle pin; outer pins to 5V and GND)
  Shoulder    → A1
  Elbow       → A2
  Wrist       → A3

⚠  Use a separate 5V / 2A+ supply for servos to avoid Arduino brown-out.

BUILD STEPS
-----------
1. Assemble arm frame mechanically; attach servos.
2. Wire servos to dedicated 5V supply; share GND with Arduino.
3. Connect signal wires to PWM-capable pins (3, 5, 6, 9).
4. Mount potentiometers to control panels.
5. Upload sketch; turn each pot to verify smooth servo response.
""",
            "distance_sensor": """\
WIRING INSTRUCTIONS — Ultrasonic Distance Meter
================================================
HC-SR04 → Arduino Uno
  VCC   → 5V
  GND   → GND
  TRIG  → Pin 9
  ECHO  → Pin 10  (use voltage divider or 1kΩ/2kΩ divider for 3.3V boards)

LCD 16x2 I2C → Arduino Uno
  VCC  → 5V
  GND  → GND
  SDA  → A4
  SCL  → A5

BUILD STEPS
-----------
1. Wire HC-SR04 and LCD as above.
2. Upload sketch.
3. Point sensor at a surface; distance displays on LCD and Serial Monitor.
4. Adjust GAS_THRESHOLD constant in code if readings seem off.
""",
            "gas_detector": """\
WIRING INSTRUCTIONS — Gas & Smoke Detector
==========================================
MQ-2 Sensor → Arduino Uno
  VCC   → 5V
  GND   → GND
  AOUT  → A0   (analog output)
  DOUT  → not used

Buzzer → Pin 8
RGB LED → Pins 9 (R), 10 (G), 11 (B) via 220Ω resistors

BUILD STEPS
-----------
1. Wire sensor, buzzer and LED.
2. Upload sketch; allow 20-second warm-up.
3. Open Serial Monitor at 9600 baud to watch raw ADC values.
4. Blow smoke near sensor; LED turns red and buzzer sounds.
5. Adjust GAS_THRESHOLD in code to tune sensitivity.
""",
            "rfid_access": """\
WIRING INSTRUCTIONS — RFID Access Control
==========================================
RC522 RFID → Arduino Uno  (SPI)
  SDA (SS) → Pin 10
  SCK      → Pin 13
  MOSI     → Pin 11
  MISO     → Pin 12
  RST      → Pin 9
  GND      → GND
  3.3V     → 3.3V  ⚠ NOT 5V

Relay → Pin 7
Buzzer → Pin 6
RGB LED → Pins 3 (R), 4 (G), 5 (B)

LCD 16x2 I2C → A4 (SDA), A5 (SCL)

BUILD STEPS
-----------
1. Wire RC522 to 3.3V only — 5V will damage it.
2. Wire relay, buzzer and LED.
3. Upload sketch; open Serial Monitor at 9600 baud.
4. Scan a card; copy its UID from the Serial Monitor.
5. Paste UID into authorisedUIDs[] array and re-upload.
""",
        }
        return instructions.get(project_key, "No wiring instructions available for this project.")

    # ── Troubleshooting ────────────────────────────────────────────────────────

    def generate_troubleshooting(self, project_key):
        """Return common troubleshooting tips."""
        common = """\
COMMON TROUBLESHOOTING TIPS
============================
1. Board not detected by PC
   → Try a different USB cable (data cable, not charge-only).
   → Install the CH340 or CP2102 USB driver for clone boards.

2. Upload error / port not found
   → Check Tools > Port in Arduino IDE.
   → Hold RESET button during upload on some boards.

3. Components not responding
   → Double-check power (VCC/GND) connections.
   → Verify the I2C address with an I2C scanner sketch if using I2C devices.

4. Erratic sensor readings
   → Add 100nF decoupling capacitors near sensor VCC/GND pins.
   → Keep sensor wires short and away from motor/relay wiring.

5. WiFi not connecting (ESP32/ESP8266)
   → Ensure SSID/password are correct (case-sensitive).
   → Only 2.4 GHz networks are supported — 5 GHz will not work.
   → Move board closer to router during testing.
"""
        project_tips = {
            "temperature_monitor": "\n6. DHT sensor shows 'nan'\n   → Check pull-up resistor (10kΩ between DATA and VCC).\n   → Try DHT11 type if DHT22 still fails.\n",
            "rfid_access":         "\n6. RFID not reading cards\n   → Confirm RC522 is on 3.3V — 5V damages it.\n   → Re-seat SPI wires; pin 10 must be SS.\n",
            "robot_arm":           "\n6. Servos twitching or not reaching position\n   → Power servos from external 5V supply, not Arduino.\n   → Add 100µF capacitor across servo power rails.\n",
            "gas_detector":        "\n6. No gas detection / always alarming\n   → Wait the full 20-second preheat before trusting readings.\n   → Adjust GAS_THRESHOLD in code to match your environment.\n",
        }
        return common + project_tips.get(project_key, "")

    # ── Full project report ────────────────────────────────────────────────────

    def generate_project_report(self, project_key):
        """Generate a complete project report as a string."""
        template = self.project_templates.get(project_key)
        if not template:
            return f"Unknown project: '{project_key}'\nAvailable: {', '.join(self.project_templates.keys())}"

        report = []
        report.append("\n" + "=" * 60)
        report.append(f"  PROJECT: {template['title']}")
        report.append("=" * 60)
        report.append(f"  {template['description']}")
        report.append(f"  Difficulty    : {template['difficulty'].upper()}")
        report.append(f"  Estimated Time: {template['estimated_time']}")
        report.append(f"  Code Language : {template['code_language'].upper()}")
        report.append(f"  Generated on  : {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        report.append("")

        report.append(self.generate_equipment_list(template["components"]))
        report.append("\n" + self.generate_build_instructions(project_key))
        report.append("\n📝 CODE\n" + "=" * 50)
        report.append(self.generate_code(project_key))
        report.append(self.generate_troubleshooting(project_key))

        return "\n".join(report)

    def list_projects(self):
        """Print all available project templates."""
        print("\n📋 AVAILABLE PROJECT TEMPLATES")
        print("=" * 50)
        for key, t in self.project_templates.items():
            print(f"  {key:<22} {t['difficulty']:<12} {t['title']}")
        print("\nUsage: python embedded_systems_guide.py <project_key>")


# ── CLI entry point ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    guide = EmbeddedSystemsGuide()

    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "list"):
        guide.list_projects()
        sys.exit(0)

    project_key = sys.argv[1].lower().replace("-", "_")
    report = guide.generate_project_report(project_key)
    print(report)

    # Optionally save to file
    if "--save" in sys.argv:
        filename = f"{project_key}_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w") as f:
            f.write(report)
        print(f"\n✅ Report saved to {filename}")