#!/usr/bin/env python3
"""
System Monitor CLI Tool
A simple command-line tool to monitor system resources
"""

import psutil
import time
import platform
from datetime import datetime
import argparse


class SystemMonitor:
    """System monitoring utility"""
    
    def __init__(self):
        self.start_time = time.time()
    
    def get_system_info(self):
        """Get basic system information"""
        return {
            'system': platform.system(),
            'node': platform.node(),
            'release': platform.release(),
            'version': platform.version(),
            'machine': platform.machine(),
            'processor': platform.processor(),
            'python_version': platform.python_version()
        }
    
    def get_cpu_info(self):
        """Get CPU information"""
        return {
            'physical_cores': psutil.cpu_count(logical=False),
            'total_cores': psutil.cpu_count(logical=True),
            'max_frequency': f"{psutil.cpu_freq().max:.2f} MHz",
            'current_frequency': f"{psutil.cpu_freq().current:.2f} MHz",
            'cpu_usage': f"{psutil.cpu_percent(interval=1)}%"
        }
    
    def get_memory_info(self):
        """Get memory information"""
        mem = psutil.virtual_memory()
        return {
            'total': self.format_bytes(mem.total),
            'available': self.format_bytes(mem.available),
            'used': self.format_bytes(mem.used),
            'percentage': f"{mem.percent}%"
        }
    
    def get_disk_info(self):
        """Get disk information"""
        disk = psutil.disk_usage('/')
        return {
            'total': self.format_bytes(disk.total),
            'used': self.format_bytes(disk.used),
            'free': self.format_bytes(disk.free),
            'percentage': f"{disk.percent}%"
        }
    
    def get_network_info(self):
        """Get network information"""
        net_io = psutil.net_io_counters()
        return {
            'bytes_sent': self.format_bytes(net_io.bytes_sent),
            'bytes_recv': self.format_bytes(net_io.bytes_recv),
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv
        }
    
    def get_process_info(self, limit=5):
        """Get top processes by CPU usage"""
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Sort by CPU usage and get top processes
        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)
        return processes[:limit]
    
    def format_bytes(self, bytes_value):
        """Format bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB"
    
    def print_header(self, title):
        """Print formatted header"""
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}\n")
    
    def print_system_info(self):
        """Display system information"""
        self.print_header("System Information")
        info = self.get_system_info()
        
        print(f"System:        {info['system']}")
        print(f"Hostname:      {info['node']}")
        print(f"Release:       {info['release']}")
        print(f"Version:       {info['version']}")
        print(f"Architecture:  {info['machine']}")
        print(f"Processor:     {info['processor']}")
        print(f"Python:        {info['python_version']}")
    
    def print_cpu_info(self):
        """Display CPU information"""
        self.print_header("CPU Information")
        cpu = self.get_cpu_info()
        
        print(f"Physical Cores: {cpu['physical_cores']}")
        print(f"Total Cores:    {cpu['total_cores']}")
        print(f"Max Frequency:  {cpu['max_frequency']}")
        print(f"Current Freq:   {cpu['current_frequency']}")
        print(f"CPU Usage:      {cpu['cpu_usage']}")
    
    def print_memory_info(self):
        """Display memory information"""
        self.print_header("Memory Information")
        mem = self.get_memory_info()
        
        print(f"Total Memory:     {mem['total']}")
        print(f"Available Memory: {mem['available']}")
        print(f"Used Memory:      {mem['used']}")
        print(f"Memory Usage:     {mem['percentage']}")
    
    def print_disk_info(self):
        """Display disk information"""
        self.print_header("Disk Information")
        disk = self.get_disk_info()
        
        print(f"Total Space:  {disk['total']}")
        print(f"Used Space:   {disk['used']}")
        print(f"Free Space:   {disk['free']}")
        print(f"Disk Usage:   {disk['percentage']}")
    
    def print_network_info(self):
        """Display network information"""
        self.print_header("Network Information")
        net = self.get_network_info()
        
        print(f"Bytes Sent:    {net['bytes_sent']}")
        print(f"Bytes Received: {net['bytes_recv']}")
        print(f"Packets Sent:   {net['packets_sent']}")
        print(f"Packets Received: {net['packets_recv']}")
    
    def print_top_processes(self, limit=5):
        """Display top processes"""
        self.print_header(f"Top {limit} Processes by CPU Usage")
        processes = self.get_process_info(limit)
        
        print(f"{'PID':<8} {'Name':<20} {'CPU %':<10} {'Memory %':<10}")
        print("-" * 50)
        
        for proc in processes:
            print(f"{proc['pid']:<8} {proc['name'][:20]:<20} "
                  f"{proc['cpu_percent'] or 0:<10.1f} "
                  f"{proc['memory_percent'] or 0:<10.1f}")
    
    def print_summary(self):
        """Print summary of all information"""
        self.print_header("System Summary")
        print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Uptime: {self.format_uptime()}")
        print()
        
        cpu = self.get_cpu_info()
        mem = self.get_memory_info()
        disk = self.get_disk_info()
        
        print(f"CPU Usage:    {cpu['cpu_usage']}")
        print(f"Memory Usage: {mem['percentage']}")
        print(f"Disk Usage:   {disk['percentage']}")
    
    def format_uptime(self):
        """Format uptime in human readable format"""
        uptime = time.time() - self.start_time
        hours = int(uptime // 3600)
        minutes = int((uptime % 3600) // 60)
        seconds = int(uptime % 60)
        return f"{hours}h {minutes}m {seconds}s"
    
    def monitor_continuous(self, interval=2):
        """Continuously monitor system resources"""
        try:
            while True:
                print("\033[H\033[J")  # Clear screen
                self.print_summary()
                print(f"\nUpdating every {interval} seconds... (Press Ctrl+C to stop)")
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\nMonitoring stopped.")


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='System Monitor CLI Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python sysmonitor.py --all          # Show all information
  python sysmonitor.py --cpu          # Show CPU information
  python sysmonitor.py --memory       # Show memory information
  python sysmonitor.py --monitor      # Continuous monitoring
        """
    )
    
    parser.add_argument('--all', action='store_true', help='Show all system information')
    parser.add_argument('--cpu', action='store_true', help='Show CPU information')
    parser.add_argument('--memory', action='store_true', help='Show memory information')
    parser.add_argument('--disk', action='store_true', help='Show disk information')
    parser.add_argument('--network', action='store_true', help='Show network information')
    parser.add_argument('--processes', action='store_true', help='Show top processes')
    parser.add_argument('--summary', action='store_true', help='Show system summary')
    parser.add_argument('--monitor', action='store_true', help='Continuous monitoring mode')
    parser.add_argument('--interval', type=int, default=2, help='Update interval for monitor mode (default: 2 seconds)')
    
    args = parser.parse_args()
    
    monitor = SystemMonitor()
    
    if args.monitor:
        monitor.monitor_continuous(args.interval)
    elif args.all:
        monitor.print_system_info()
        monitor.print_cpu_info()
        monitor.print_memory_info()
        monitor.print_disk_info()
        monitor.print_network_info()
        monitor.print_top_processes()
    elif args.cpu:
        monitor.print_cpu_info()
    elif args.memory:
        monitor.print_memory_info()
    elif args.disk:
        monitor.print_disk_info()
    elif args.network:
        monitor.print_network_info()
    elif args.processes:
        monitor.print_top_processes()
    elif args.summary:
        monitor.print_summary()
    else:
        # Default: show summary
        monitor.print_summary()


if __name__ == '__main__':
    main()