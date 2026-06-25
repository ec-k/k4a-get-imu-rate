import argparse
import statistics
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
            timestamps.append(imu["acc_timestamp"])
        except EOFError:
            break

    playback.close()

    if len(timestamps) < 2:
        print("error: not enough IMU samples", file=sys.stderr)
        sys.exit(1)

    # Compute instantaneous rates (Hz) from consecutive timestamp intervals (us)
    rates = [1e6 / (timestamps[i + 1] - timestamps[i]) for i in range(len(timestamps) - 1)]

    mean_rate = statistics.mean(rates)
    std_rate = statistics.stdev(rates)

    print(f"mean: {mean_rate:.2f} Hz")
    print(f"std:  {std_rate:.2f} Hz")


if __name__ == "__main__":
    main()
