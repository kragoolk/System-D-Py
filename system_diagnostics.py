#!/usr/bin/env python3
"""
System Diagnostics Tool - Imperial Sci-Fi Edition
A futuristic menu-driven script to display system diagnostics including
memory, CPU, network bandwidth, thread load, and more.
"""

import sys
import subprocess
import time
import os

# Fix Windows encoding issues
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    os.system('color')  # Enable ANSI colors on Windows

# Check and install dependencies
def install_dependencies():
    """Check and install required dependencies"""
    required = {'psutil': 'psutil', 'rich': 'rich'}
    missing = []

    for module_name, package_name in required.items():
        try:
            __import__(module_name)
        except ImportError:
            missing.append(package_name)

    if missing:
        print(f"Installing dependencies: {', '.join(missing)}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing, 
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("Dependencies installed successfully!")
            time.sleep(1)
        except subprocess.CalledProcessError:
            print(f"Error: Failed to install dependencies. Please install manually: pip install {' '.join(missing)}")
            sys.exit(1)

install_dependencies()

import psutil
import platform
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
from rich import box
from datetime import datetime

console = Console()

# Imperial-style spinner frames
IMPERIAL_SPINNER = ['|', '/', '-', '\\']

def show_imperial_loading(message, duration=1.5):
    """Show Imperial-style loading animation that updates on same line"""
    spinner_index = 0
    start_time = time.time()

    with console.status(f"[bold cyan]{message}[/bold cyan]", spinner="line") as status:
        while time.time() - start_time < duration:
            time.sleep(0.05)

def get_size(bytes):
    """Convert bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024.0

def print_header(text):
    """Print a futuristic header"""
    console.print()
    console.print(Panel(
        Text(text, style="bold cyan", justify="center"),
        border_style="bright_blue",
        box=box.DOUBLE
    ))

def system_info():
    """Display basic system information"""
    show_imperial_loading("ACCESSING SYSTEM CORE DATA", 1.5)
    print_header(">> SYSTEM INFORMATION <<")

    uname = platform.uname()
    table = Table(show_header=False, box=box.ROUNDED, border_style="cyan")
    table.add_column("Property", style="bold green")
    table.add_column("Value", style="bright_white")

    table.add_row("System", uname.system)
    table.add_row("Node Name", uname.node)
    table.add_row("Release", uname.release)
    table.add_row("Version", uname.version)
    table.add_row("Machine", uname.machine)
    table.add_row("Processor", uname.processor)

    console.print(table)

def cpu_info():
    """Display CPU information with visual bars"""
    show_imperial_loading("SCANNING PROCESSOR CORES", 1.5)
    print_header(">> CPU INFORMATION <<")

    # Basic CPU info
    table = Table(show_header=False, box=box.ROUNDED, border_style="red")
    table.add_column("Property", style="bold yellow")
    table.add_column("Value", style="bright_white")

    table.add_row("Physical Cores", str(psutil.cpu_count(logical=False)))
    table.add_row("Total Cores", str(psutil.cpu_count(logical=True)))

    cpu_freq = psutil.cpu_freq()
    if cpu_freq:
        table.add_row("Max Frequency", f"{cpu_freq.max:.2f} Mhz")
        table.add_row("Current Frequency", f"{cpu_freq.current:.2f} Mhz")

    console.print(table)

    # CPU usage per core with progress bars
    console.print("\n[bold yellow]CPU Usage Per Core:[/bold yellow]")
    cpu_percentages = psutil.cpu_percent(percpu=True, interval=1)

    for i, percentage in enumerate(cpu_percentages):
        color = "green" if percentage < 50 else "yellow" if percentage < 80 else "red"
        bar_length = int(percentage / 2)
        bar = "#" * bar_length + "-" * (50 - bar_length)
        console.print(f"  Core {i:2d}: [{color}]{bar}[/{color}] {percentage:5.1f}%")

    total_cpu = psutil.cpu_percent()
    console.print(f"\n[bold cyan]Total CPU Usage:[/bold cyan] [bold {'red' if total_cpu > 80 else 'yellow' if total_cpu > 50 else 'green'}]{total_cpu}%[/]")

def memory_info():
    """Display memory information"""
    show_imperial_loading("ANALYZING MEMORY BANKS", 1.5)
    print_header(">> MEMORY INFORMATION <<")

    # Virtual Memory
    svmem = psutil.virtual_memory()
    mem_table = Table(title="RAM", box=box.ROUNDED, border_style="magenta")
    mem_table.add_column("Metric", style="bold cyan")
    mem_table.add_column("Value", style="bright_white")
    mem_table.add_column("Percentage", style="bold yellow")

    mem_table.add_row("Total", get_size(svmem.total), "")
    mem_table.add_row("Available", get_size(svmem.available), "")
    mem_table.add_row("Used", get_size(svmem.used), f"{svmem.percent}%")

    console.print(mem_table)

    # Visual bar for memory usage
    color = "green" if svmem.percent < 50 else "yellow" if svmem.percent < 80 else "red"
    bar_length = int(svmem.percent / 2)
    bar = "#" * bar_length + "-" * (50 - bar_length)
    console.print(f"[{color}]{bar}[/{color}] {svmem.percent}%\n")

    # Swap Memory
    swap = psutil.swap_memory()
    swap_table = Table(title="SWAP Memory", box=box.ROUNDED, border_style="blue")
    swap_table.add_column("Metric", style="bold cyan")
    swap_table.add_column("Value", style="bright_white")
    swap_table.add_column("Percentage", style="bold yellow")

    swap_table.add_row("Total", get_size(swap.total), "")
    swap_table.add_row("Free", get_size(swap.free), "")
    swap_table.add_row("Used", get_size(swap.used), f"{swap.percent}%")

    console.print(swap_table)

def disk_info():
    """Display disk information"""
    show_imperial_loading("PROBING STORAGE SECTORS", 1.5)
    print_header(">> DISK INFORMATION <<")

    partitions = psutil.disk_partitions()

    for partition in partitions:
        table = Table(title=f"Device: {partition.device}", box=box.ROUNDED, border_style="green")
        table.add_column("Property", style="bold cyan")
        table.add_column("Value", style="bright_white")

        table.add_row("Mountpoint", partition.mountpoint)
        table.add_row("Filesystem", partition.fstype)

        try:
            usage = psutil.disk_usage(partition.mountpoint)
            table.add_row("Total Size", get_size(usage.total))
            table.add_row("Used", get_size(usage.used))
            table.add_row("Free", get_size(usage.free))
            table.add_row("Percentage", f"{usage.percent}%")

            console.print(table)

            # Visual bar
            color = "green" if usage.percent < 50 else "yellow" if usage.percent < 80 else "red"
            bar_length = int(usage.percent / 2)
            bar = "#" * bar_length + "-" * (50 - bar_length)
            console.print(f"[{color}]{bar}[/{color}] {usage.percent}%\n")

        except PermissionError:
            table.add_row("Status", "[red]Permission Denied[/red]")
            console.print(table)

def network_info():
    """Display network information"""
    show_imperial_loading("ESTABLISHING NETWORK UPLINK", 1.5)
    print_header(">> NETWORK INFORMATION <<")

    # Network interfaces
    if_addrs = psutil.net_if_addrs()

    for interface_name, interface_addresses in if_addrs.items():
        for address in interface_addresses:
            if str(address.family) == 'AddressFamily.AF_INET':
                table = Table(title=f"Interface: {interface_name}", box=box.ROUNDED, border_style="cyan")
                table.add_column("Property", style="bold yellow")
                table.add_column("Value", style="bright_white")

                table.add_row("IP Address", address.address)
                table.add_row("Netmask", address.netmask)
                if address.broadcast:
                    table.add_row("Broadcast IP", address.broadcast)

                console.print(table)

    # Network statistics
    net_io = psutil.net_io_counters()
    stats_table = Table(title="Network Statistics", box=box.ROUNDED, border_style="magenta")
    stats_table.add_column("Metric", style="bold cyan")
    stats_table.add_column("Value", style="bright_white")

    stats_table.add_row("Total Bytes Sent", get_size(net_io.bytes_sent))
    stats_table.add_row("Total Bytes Received", get_size(net_io.bytes_recv))
    stats_table.add_row("Packets Sent", str(net_io.packets_sent))
    stats_table.add_row("Packets Received", str(net_io.packets_recv))

    console.print(stats_table)

def process_info():
    """Display process and thread information"""
    show_imperial_loading("IDENTIFYING ACTIVE PROCESSES", 1.5)
    print_header(">> PROCESS & THREAD INFORMATION <<")

    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'num_threads']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    # Sort by CPU usage
    processes = sorted(processes, key=lambda x: x['cpu_percent'] or 0, reverse=True)[:10]

    # Summary
    total_processes = len(list(psutil.process_iter()))
    total_threads = sum([p.num_threads() for p in psutil.process_iter()])

    summary_table = Table(show_header=False, box=box.ROUNDED, border_style="yellow")
    summary_table.add_column("Property", style="bold cyan")
    summary_table.add_column("Value", style="bright_white")

    summary_table.add_row("Total Processes", str(total_processes))
    summary_table.add_row("Total Threads", str(total_threads))

    console.print(summary_table)

    # Top processes
    console.print("\n[bold yellow]Top 10 Processes by CPU Usage:[/bold yellow]")
    proc_table = Table(box=box.ROUNDED, border_style="red")
    proc_table.add_column("PID", style="cyan", justify="right")
    proc_table.add_column("Name", style="green")
    proc_table.add_column("CPU %", style="yellow", justify="right")
    proc_table.add_column("Memory %", style="magenta", justify="right")
    proc_table.add_column("Threads", style="blue", justify="right")

    for proc in processes:
        cpu_color = "red" if (proc['cpu_percent'] or 0) > 50 else "yellow" if (proc['cpu_percent'] or 0) > 20 else "green"
        proc_table.add_row(
            str(proc['pid']),
            proc['name'][:28],
            f"[{cpu_color}]{proc['cpu_percent']:.1f}[/{cpu_color}]",
            f"{proc['memory_percent']:.2f}",
            str(proc['num_threads'])
        )

    console.print(proc_table)

def display_menu():
    """Display the futuristic main menu"""
    console.clear()

    # Imperial header
    console.print("[bold red]" + "="*60 + "[/bold red]")
    console.print("[bold bright_white]        IMPERIAL SYSTEM DIAGNOSTICS TERMINAL[/bold bright_white]")
    console.print("[bold red]" + "="*60 + "[/bold red]")
    console.print(f"[dim]        [{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] - CLEARANCE LEVEL: MAXIMUM[/dim]\n")

    menu_panel = Panel(
        "[bold green][1][/] System Information\n"
        "[bold yellow][2][/] CPU Information\n"
        "[bold magenta][3][/] Memory Information\n"
        "[bold cyan][4][/] Disk Information\n"
        "[bold blue][5][/] Network Information\n"
        "[bold red][6][/] Process & Thread Information\n"
        "[bold white][7][/] Display All Diagnostics\n\n"
        "[bold bright_black][0][/] Terminate Session\n",
        title="[bold red]COMMAND OPTIONS[/bold red]",
        border_style="bright_red",
        box=box.DOUBLE_EDGE
    )

    console.print(menu_panel)

def main():
    """Main function to run the diagnostic tool"""
    try:
        # Initial boot sequence
        console.clear()
        console.print("[bold red]" + "="*60 + "[/bold red]")
        console.print("[bold bright_white]           IMPERIAL DIAGNOSTICS SYSTEM v2.1[/bold bright_white]")
        console.print("[bold red]" + "="*60 + "[/bold red]")
        show_imperial_loading("INITIALIZING COMMAND INTERFACE", 2)
        time.sleep(0.5)

        while True:
            display_menu()

            console.print()
            choice = Prompt.ask("[bold red]>>>[/bold red] [bold cyan]ENTER COMMAND[/bold cyan]", 
                              choices=["0", "1", "2", "3", "4", "5", "6", "7"])

            console.clear()

            if choice == '1':
                system_info()
            elif choice == '2':
                cpu_info()
            elif choice == '3':
                memory_info()
            elif choice == '4':
                disk_info()
            elif choice == '5':
                network_info()
            elif choice == '6':
                process_info()
            elif choice == '7':
                system_info()
                cpu_info()
                memory_info()
                disk_info()
                network_info()
                process_info()
            elif choice == '0':
                console.print()
                show_imperial_loading("TERMINATING SESSION", 1.5)
                console.print(Panel(
                    "[bold red]SYSTEM SHUTDOWN COMPLETE[/bold red]\n[dim]Connection Severed[/dim]",
                    border_style="red",
                    box=box.DOUBLE
                ))
                time.sleep(1)
                break

            if choice != '0':
                console.print("\n")
                Prompt.ask("[dim]Press Enter to return to command center[/dim]", default="")

    except KeyboardInterrupt:
        console.print("\n[bold red]!!! EMERGENCY OVERRIDE DETECTED !!![/bold red]")
        console.print("[bold red]SESSION TERMINATED[/bold red]")
        sys.exit(0)

if __name__ == "__main__":
    main()
