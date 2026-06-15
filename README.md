# CCTV Storage Planner

A **Python** CLI that estimates how much disk a CCTV deployment needs — given the
number of cameras, bitrate, recording hours per day, and retention period. Takes
the guesswork out of sizing NVR storage before a deployment.

Standard library only.

## The math

```
per-camera GB/day = bitrate(Mbps) × 3600 × hours/day ÷ 8 ÷ 1000
total GB          = per-camera GB/day × cameras × retention(days)
```

(8 converts megabits→megabytes; ÷1000 converts MB→GB.)

## Usage

```bash
# 16 cameras, 4 Mbps each, recording 24h/day, kept 30 days
python storage_planner.py --cameras 16 --bitrate 4 --hours 24 --days 30

# motion-only recording (8h/day), 90-day retention
python storage_planner.py -c 8 -b 2 -H 8 -d 90
```

## Example output

```
CCTV STORAGE ESTIMATE
-----------------------------------------
Cameras............ 16
Bitrate/camera..... 4 Mbps
Recording.......... 24 h/day
Retention.......... 30 days
-----------------------------------------
Per camera/day..... 43.2 GB
All cameras/day.... 691.2 GB
Total required..... 20.74 TB
Suggested (RAID +20% headroom)... 24.89 TB
```

## Options

| Flag | Long form     | Default | Meaning                       |
|------|---------------|---------|-------------------------------|
| `-c` | `--cameras`   | 8       | number of cameras             |
| `-b` | `--bitrate`   | 4       | per-camera bitrate in Mbps    |
| `-H` | `--hours`     | 24      | recording hours per day       |
| `-d` | `--days`      | 30      | retention period in days      |

## License

MIT — see [LICENSE](LICENSE).
