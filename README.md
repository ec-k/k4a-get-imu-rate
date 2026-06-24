# k4a-get-imu-rate

Calculate the IMU sample rate from an Azure Kinect MKV recording.

## Requirements

- [Azure Kinect SDK](https://github.com/microsoft/Azure-Kinect-Sensor-SDK) installed on the system
- Python 3.12+

## Installation

```bash
uv pip install pyk4a
```

## Usage

```bash
python main.py <path/to/recording.mkv>
```

## Output

Prints the accelerometer sample rate in Hz to stdout.

```
1666.23
```

## How It Works

Reads all IMU samples from the MKV file via `pyk4a`'s playback API, collects `acc_timestamp_usec` values, then computes:

```
rate = (N - 1) / (t_last - t_first)
```
