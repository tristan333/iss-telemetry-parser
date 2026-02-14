# ISS Telemetry Log Parser

Real-time ISS position tracking and analysis using NASA's Open Notify API.

## Features
- Fetches live ISS telemetry data
- Parses position logs into structured data
- Calculates orbital velocity
- Detects passes near specified locations

## Usage
```python
# Generate log data
python iss_log.py

# Or parse existing logs
positions = parse_iss_log("iss_telemetry_20260214.log")
```

## Example Output
```
Average velocity: 27,580 km/h
Positions within 500km of NYC: 3
```
```

2. **Split into separate files** (shows organization):
```
iss-tracker/
├── README.md
├── collect_data.py      # Data collection functions
├── parse_logs.py        # Parser functions
├── analyze.py           # Analysis functions
└── sample_logs/         # Example log files