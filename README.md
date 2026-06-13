# Smart Agriculture Monitoring & Edge Automation System

An end-to-end IoT ecosystem featuring an ESP32-based virtual edge gateway, cloud-based telemetry transmission via MQTT, and a localized Python analytics and automated data-logging backend. 

This system dynamically monitors micro-climate data, soil characteristics, and storage metrics while employing a fail-safe localized automation rules engine to manage irrigation cycles safely.

---

## 🏢 System Architecture & Data Flow

The system architecture forms a reactive telemetry loop divided into three primary tiers:

```text
[ Virtual Edge Hardware ] ──(WiFi / MQTT)──► [ Cloud MQTT Broker ]
       (ESP32 NodeMCU)                             (HiveMQ)
              │                                        │
     (Local Edge Rules)                                │ (Paho-MQTT Sub)
              ▼                                        ▼
    [ Relay / Pump State ]                    [ Python Backend Engine ]
                                                       │
                                            ┌──────────┴──────────┐
                                            ▼                     ▼
                                    [ Live Alert CLI ]   [ Persistent CSV Log ]