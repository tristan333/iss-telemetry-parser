import requests
import json
import time
from datetime import datetime

def fetch_iss_position():
    """Get current ISS position from NASA API"""
    url = "http://api.open-notify.org/iss-now.json"
    response = requests.get(url)
    return response.json()

def create_iss_log(duration_minutes=5, interval_seconds=10):
    """Fetch ISS positions and write to log file"""
    filename = f"iss_telemetry_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    
    with open(filename, 'w') as f:
        end_time = time.time() + (duration_minutes * 60)
        
        while time.time() < end_time:
            data = fetch_iss_position()
            timestamp = datetime.fromtimestamp(data['timestamp'])
            lat = data['iss_position']['latitude']
            lon = data['iss_position']['longitude']
            
            # Write in log format
            log_line = f"{timestamp.isoformat()} ISS_POSITION lat={lat} lon={lon}\n"
            f.write(log_line)
            print(log_line.strip())
            
            time.sleep(interval_seconds)
    
    return filename

# COMMENT THIS OUT - you already have data:
# log_file = create_iss_log(duration_minutes=5)
# print(f"\nLog saved to: {log_file}")

# Use your existing log file instead:
log_file = "iss_telemetry_20260214_134836.log"

# Add this at the bottom of your file to see the logs:
print("\n--- Log contents ---")
with open(log_file, 'r') as f:
    for i, line in enumerate(f):
        print(line.strip())
        if i >= 5:  # Just show first 5 lines
            print("...")
            break


def parse_iss_log(filename):
    """Parse ISS telemetry log and extract positions"""
    positions = []
    
    with open(filename, 'r') as f:
        for line in f:
            parts = line.split()
            timestamp = parts[0]
            latitude = float(parts[2].split('=')[1])
            longitude = float(parts[3].split('=')[1])
            
            position = {
                'timestamp': timestamp,
                'lat': latitude,
                'lon': longitude
            }
            positions.append(position)
    
    return positions

# Test your parser:
positions = parse_iss_log(log_file)
print(f"\nParsed {len(positions)} positions")
print(f"First position: {positions[0]}")

def calculate_distance(pos1, pos2):
    """Calculate distance between two lat/lon positions (rough approximation)"""
    lat_diff = abs(pos2['lat'] - pos1['lat'])
    lon_diff = abs(pos2['lon'] - pos1['lon'])
    # Rough distance in km (1 degree ≈ 111 km)
    distance = ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111
    return distance

def calculate_velocity(positions):
    """Calculate ISS velocity between positions"""
    velocities = []
    
    for i in range(len(positions) - 1):
        distance = calculate_distance(positions[i], positions[i+1])
        # Assuming ~10 seconds between readings
        velocity_km_per_sec = distance / 10
        velocity_km_per_hour = velocity_km_per_sec * 3600
        
        velocities.append({
            'timestamp': positions[i]['timestamp'],
            'velocity_kmh': round(velocity_km_per_hour, 2)
        })
    
    return velocities

def is_near_nyc(position, nyc_lat=40.7128, nyc_lon=-74.0060, threshold_km=500):
    """Check if ISS is within threshold distance of NYC"""
    lat_diff = abs(position['lat'] - nyc_lat)
    lon_diff = abs(position['lon'] - nyc_lon)
    distance = ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111
    
    return distance < threshold_km

# Run the analysis:
positions = parse_iss_log(log_file)
print(f"\nParsed {len(positions)} positions")
print(f"First position: {positions[0]}")

print("\n--- ISS Analysis ---")
velocities = calculate_velocity(positions)
print(f"Average velocity: {sum(v['velocity_kmh'] for v in velocities) / len(velocities):.2f} km/h")
print(f"Max velocity: {max(v['velocity_kmh'] for v in velocities):.2f} km/h")

nyc_passes = [p for p in positions if is_near_nyc(p)]
print(f"\nPositions within 500km of NYC: {len(nyc_passes)}")
if nyc_passes:
    print(f"Closest pass: {nyc_passes[0]}")