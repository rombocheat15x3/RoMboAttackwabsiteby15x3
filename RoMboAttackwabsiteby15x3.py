import os
import time
import random
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align

console = Console()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

#==================== BANNER ====================
banner = """
██████╗ ██████╗ ███╗   ███╗██████╗  ██████╗ 
██╔══██╗██╔═══██╗████╗ ████║██╔══██╗██╔═══██╗
██████╔╝██║   ██║██╔████╔██║██████╔╝██║   ██║
██╔══██╗██║   ██║██║╚██╔╝██║██╔══██╗██║   ██║
██║  ██║╚██████╔╝██║ ╚═╝ ██║██████╔╝╚██████╔╝
╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═════╝  ╚═════╝
     ⚡ Rombo DDoS & Booster - BOTNET⚡
"""

#==================== LOGIN ====================
def login():
    clear()
    console.print(Panel("[bold red]BotNet By RoMbooTheKing s2l[/bold red]", border_style="red"))
    user = console.input("[red]Username:[/red] ")
    pwd = console.input("[red]Password:[/red] ", password=True)

    if user == "rombo" and pwd == "15x3":
        console.print("[bold green]ACCESS GRANTED[/bold green]")
        time.sleep(1)
    else:
        console.print("[bold red]ACCESS DENIED[/bold red]")
        time.sleep(1)
        login()

#==================== MATRIX EFFECT ====================
chars = "01$#%&"
def matrix(duration=1.5):
    start = time.time()
    while time.time() - start < duration:
        line = "".join(random.choice(chars) for _ in range(console.width))
        console.print(line, style="red")
        time.sleep(0.05)

#==================== BOTNET ATTACK ====================
def BOTNET_attack(method, target, duration):
    clear()
    matrix()

    console.print(Panel(
        f"[bold red]{method} ATTACK INITIATED[/bold red]\n"
        f"Target: [green]{target}[/green]\n"
        f"Owner: [cyan]RoMboo[/cyan]\n"
        f"Instagram: [cyan]_Ssoufianne[/cyan]\n"
        f"Layer: [yellow]{'7' if method in L7_METHODS else '4'}[/yellow]",
        border_style="red"
    ))

    end = time.time() + duration
    packets = 0

    while time.time() < end:
        inc = random.randint(5000, 18000)
        packets += inc

        BOTNET_msg = random.choice([
            "Connecting to botnet nodes...",
            "Spoofing user-agents...",
            "Injecting browser payloads...",
            "Encrypting headers TLS1.3...",
            "Simulating HTTP/2 handshake...",
            "Bypassing WAF fingerprints...",
            "Reverse Proxy Disguised...",
            "Anti-DDOS Firewall Avoided...",
            "Forging TLS Fingerprint...",
            "Simulating Load Balancer Attack..."
        ])

        console.print(f"[red]PACKETS ➤[/red] {packets}   [cyan]{BOTNET_msg}[/cyan]")
        time.sleep(0.3)

    console.print(Panel(
        f"[bold green]ATTACK COMPLETED[/bold green]\n"
        f"Packets Sent: {packets}",
        border_style="green"
    ))
    input("\nPress ENTER to continue...")

#==================== METHODS ====================
L7_METHODS = [".bypass", ".raw", ".slow", ".browser", ".head"]
L4_METHODS = [".udp", ".tcp", ".http", ".icmp"]

def methods_menu():
    menu = """
[red]DDoS METHODS (BOTNET) - L4/L7[/red]

[cyan]L4 (Network)[/cyan]
.udp       <ip> <time>
.tcp       <ip> <time>
.icmp      <ip> <time>
.http      <site> <time>

[cyan]L7 (Application)[/cyan]
.bypass    <site> <time>
.raw       <site> <time>
.slow      <site> <time>
.browser   <site> <time>
.head      <site> <time>

[cyan]SYSTEM[/cyan]
clear
exit
"""
    console.print(Panel(menu, border_style="red"))

#==================== MAIN ====================
def main():
    login()
    clear()
    console.print(Align.center(Text(banner, style="bold red")))
    methods_menu()

    while True:
        cmd = console.input("[red][RoMbootheKing] > [/red]").strip().lower()

        if cmd == "exit":
            console.print("[cyan]Exiting...[/cyan]")
            break

        elif cmd == "clear":
            clear()
            console.print(Align.center(Text(banner, style="bold red")))
            methods_menu()

        elif any(cmd.startswith(m) for m in L4_METHODS + L7_METHODS):
            try:
                method, target, t = cmd.split()
                BOTNET_attack(method.upper(), target, int(t))
                clear()
                console.print(Align.center(Text(banner, style="bold red")))
                methods_menu()
            except:
                console.print("[red]Usage Example: .udp 1.1.1.1 10[/red]")

        else:
            console.print("[red]Unknown command[/red]")

if __name__ == "__main__":
    main()
