#!/usr/bin/env python3
"""CCTV Storage Planner.

Estimate NVR/disk storage for a CCTV deployment from camera count, bitrate,
recording hours, and retention days. Standard library only.
"""
import argparse


def gb_per_camera_per_day(bitrate_mbps: float, hours_per_day: float) -> float:
    """GB recorded by one camera in a day at the given bitrate."""
    # Mbps * seconds = megabits; /8 -> megabytes; /1000 -> gigabytes
    seconds = 3600 * hours_per_day
    megabits = bitrate_mbps * seconds
    return megabits / 8 / 1000


def fmt_size(gb: float) -> str:
    """Human-friendly GB/TB string."""
    if gb >= 1000:
        return f"{gb / 1000:.2f} TB"
    return f"{gb:.1f} GB"


def estimate(cameras: int, bitrate: float, hours: float, days: int):
    per_cam_day = gb_per_camera_per_day(bitrate, hours)
    all_cam_day = per_cam_day * cameras
    total = all_cam_day * days
    suggested = total * 1.2  # 20% headroom
    return per_cam_day, all_cam_day, total, suggested


def main():
    parser = argparse.ArgumentParser(description="Estimate CCTV storage needs.")
    parser.add_argument("-c", "--cameras", type=int, default=8)
    parser.add_argument("-b", "--bitrate", type=float, default=4, help="Mbps per camera")
    parser.add_argument("-H", "--hours", type=float, default=24, help="recording hours/day")
    parser.add_argument("-d", "--days", type=int, default=30, help="retention days")
    args = parser.parse_args()

    if min(args.cameras, args.bitrate, args.hours, args.days) <= 0:
        raise SystemExit("All values must be greater than zero.")

    per_cam_day, all_cam_day, total, suggested = estimate(
        args.cameras, args.bitrate, args.hours, args.days
    )

    print("\nCCTV STORAGE ESTIMATE")
    print("-" * 41)
    print(f"Cameras............ {args.cameras}")
    print(f"Bitrate/camera..... {args.bitrate:g} Mbps")
    print(f"Recording.......... {args.hours:g} h/day")
    print(f"Retention.......... {args.days} days")
    print("-" * 41)
    print(f"Per camera/day..... {fmt_size(per_cam_day)}")
    print(f"All cameras/day.... {fmt_size(all_cam_day)}")
    print(f"Total required..... {fmt_size(total)}")
    print(f"Suggested (RAID +20% headroom)... {fmt_size(suggested)}\n")


if __name__ == "__main__":
    main()
