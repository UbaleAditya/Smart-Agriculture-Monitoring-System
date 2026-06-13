import os
import json
import csv
from datetime import datetime
import paho.mqtt.client as mqtt

# --- Configuration Constants ---
MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_TOPIC = "farm/node1/data"
DATA_FILE_PATH = os.path.join("data", "sensor_data.csv")

# Ensure the data storage directory exists locally
os.makedirs("data", exist_ok=True)

# Initialize the tracking CSV spreadsheet file if it doesn't exist yet [cite: 141]
if not os.path.exists(DATA_FILE_PATH):
    with open(DATA_FILE_PATH, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Temperature (°C)", "Humidity (%)", "Soil Moisture", "Light Intensity", "Reservoir Level", "Pump Status"])

print("=========================================================")
print("     SMART AGRI MONITORING SYSTEM: LOCAL BACKEND ENGINE  ")
print("=========================================================")
print(f"Connecting to remote cloud network broker: {MQTT_BROKER}...")

# Callback triggered when connection to the cloud broker succeeds
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[SUCCESS] Server connected to broker. Subscribing to topic: '{MQTT_TOPIC}'")
        client.subscribe(MQTT_TOPIC)
    else:
        print(f"[ERROR] Connection rejected. Response state code: {rc}")

# Callback triggered when a new data message drops into our topic channel
def on_message(client, userdata, msg):
    raw_payload = msg.payload.decode("utf-8")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    try:
        # Convert incoming JSON payload string into a Python Dictionary
        data = json.loads(raw_payload)
        
        # Pull distinct metrics out of the dictionary map
        temp = data.get("temp")
        hum = data.get("hum")
        soil = data.get("soil")
        light = data.get("light")
        w_level = data.get("water_level")
        pump = data.get("pump_status")

        # 1. Output clean visual tracking logs directly to the command line console [cite: 138]
        print(f"\n📡 Telemetry Stream Captured [{timestamp}]")
        print(f" ├── Climate: {temp}°C | Humidity: {hum}%")
        print(f" ├── Soil Moisture: {soil} | Ambient Light: {light}")
        print(f" ├── Reservoir Security Level: {w_level}")
        print(f" └── Direct Pump Actuator State: {pump}")

        # 2. Run Python Analytics Rules Engine to print high-visibility system alerts [cite: 158]
        if soil < 1500 and "LOCKED_OUT" not in str(pump):
            print(" ⚠️  [ALERT]: Automated edge irrigation actively watering dry field plots.")
        if temp > 35.0:
            print(" 🔥 [WARNING]: High ambient thermal readings detected! Risk of plant dehydration.")
        if w_level < 1000:
            print(" 🚨 [CRITICAL]: Main water supply storage empty. Safety shutdown override active!")

        # 3. Log data records by appending a new tracking line to the spreadsheet file [cite: 141]
        with open(DATA_FILE_PATH, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, temp, hum, soil, light, w_level, pump])
            
    except json.JSONDecodeError:
        print(f"❌ [PARSE ERROR] Intercepted non-JSON formatted string packet: {raw_payload}")
    except Exception as e:
        print(f"❌ [SYSTEM FAULT] Unexpected loop handler interruption: {str(e)}")

# Create network engine client instance configuration
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Bind network client and connect to public cloud infrastructure
client.connect(MQTT_BROKER, MQTT_PORT, 60)

# Start a non-blocking background network connection polling loop
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("\n[SHUTDOWN] Terminating server consumer gracefully. Closing operational log pipelines.")