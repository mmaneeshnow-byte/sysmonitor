# System Monitor CLI Tool

A simple yet powerful command-line tool for monitoring system resources on Linux, macOS, and Windows.

## Features

- 🖥️ **System Information**: Display detailed system specs
- ⚡ **CPU Monitoring**: Real-time CPU usage and frequency
- 💾 **Memory Analysis**: RAM usage and availability
- 💿 **Disk Space**: Storage usage and free space
- 🌐 **Network Stats**: Network traffic statistics
- 📊 **Process List**: Top processes by CPU usage
- 🔄 **Continuous Monitoring**: Live system monitoring mode

## Installation

### Prerequisites

- Python 3.6 or higher
- psutil library

### Install Dependencies

```bash
pip install psutil
```

### Clone the Repository

```bash
git clone https://github.com/mmaneeshnow-byte/sysmonitor.git
cd sysmonitor
```

## Usage

### Basic Commands

```bash
# Show system summary (default)
python sysmonitor.py

# Show all system information
python sysmonitor.py --all

# Show specific information
python sysmonitor.py --cpu
python sysmonitor.py --memory
python sysmonitor.py --disk
python sysmonitor.py --network
python sysmonitor.py --processes
python sysmonitor.py --summary
```

### Continuous Monitoring

```bash
# Monitor system continuously (updates every 2 seconds)
python sysmonitor.py --monitor

# Custom update interval (5 seconds)
python sysmonitor.py --monitor --interval 5
```

## Examples

### View All System Information

```bash
$ python sysmonitor.py --all

============================================================
  System Information
============================================================

System:        Linux
Hostname:      your-computer
Release:       5.15.0-76-generic
Version:       #76-Ubuntu SMP Fri Nov 10 14:36:05 UTC 2023
Architecture:  x86_64
Processor:     x86_64
Python:        3.10.12

============================================================
  CPU Information
============================================================

Physical Cores: 8
Total Cores:    16
Max Frequency:  4800.00 MHz
Current Freq:   1200.00 MHz
CPU Usage:      15.2%
```

### Continuous Monitoring

```bash
$ python sysmonitor.py --monitor

============================================================
  System Summary
============================================================

Timestamp: 2024-01-15 10:30:45
Uptime: 0h 0m 5s

CPU Usage:    12.5%
Memory Usage: 45.2%
Disk Usage:   62.8%

Updating every 2 seconds... (Press Ctrl+C to stop)
```

## Requirements

- Python 3.6+
- psutil >= 5.8.0

## Platform Support

- ✅ Linux
- ✅ macOS
- ✅ Windows
- ✅ BSD

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## Author

Maneesh - [GitHub](https://github.com/mmaneeshnow-byte)

## Acknowledgments

- Built with [psutil](https://github.com/giampaolo/psutil)
- Inspired by various system monitoring tools