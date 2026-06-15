import re


def to_json(ping_result: str) -> dict:
    try:
        # Header
        header_match = re.search(
            r"^(\d+):\s+([^:]+):\s+(.+)$",
            ping_result,
            re.MULTILINE
        )

        count = int(header_match.group(1))
        timestamp = header_match.group(2).strip()
        site = header_match.group(3).strip()

        # Packet statistics
        packet_match = re.search(
            r"(\d+)\s+packets transmitted,\s+"
            r"(\d+)\s+received,\s+"
            r"(\d+)%\s+packet loss,\s+"
            r"time\s+(\d+)ms",
            ping_result
        )

        # RTT statistics
        rtt_match = re.search(
            r"rtt min/avg/max/mdev = "
            r"([\d.]+)/([\d.]+)/([\d.]+)/([\d.]+)\s+ms",
            ping_result
        )

        result = {
            "count": count,
            "timestamp": timestamp,
            "website": site,
            "packets_transmitted": int(packet_match.group(1)),
            "packets_received": int(packet_match.group(2)),
            "packet_loss_percent": int(packet_match.group(3)),
            "time_ms": int(packet_match.group(4)),
            "rtt_min_ms": float(rtt_match.group(1)),
            "rtt_avg_ms": float(rtt_match.group(2)),
            "rtt_max_ms": float(rtt_match.group(3)),
            "rtt_mdev_ms": float(rtt_match.group(4)),
        }
        return result
    except Exception as e:
        print(f"Error parsing ping result: {e}")
        return {}
