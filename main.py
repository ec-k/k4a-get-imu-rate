import argparse
import sys

from pyk4a import PyK4APlayback


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate IMU sample rate from an Azure Kinect MKV file."
    )
    parser.add_argument("mkv_path", help="Path to the MKV file")
    args = parser.parse_args()

    playback = PyK4APlayback(args.mkv_path)
    playback.open()

    timestamps: list[int] = []
    while True:
        try:
            imu = playback.get_next_imu_sample()
            timestamps.append(imu["acc_timestamp_usec"])
        except EOFError:
            break

    playback.close()

    if len(timestamps) < 2:
        print("error: not enough IMU samples", file=sys.stderr)
        sys.exit(1)

    duration_sec = (timestamps[-1] - timestamps[0]) / 1e6
    rate = (len(timestamps) - 1) / duration_sec

    print(f"{rate:.2f}")


if __name__ == "__main__":
    main()
