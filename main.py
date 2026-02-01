#!/usr/bin/env python3
import argparse
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from tj_scaner.validator import validate_domain
from tj_scaner.censys_source import censys_enum
from tj_scaner.crtsh_source import crtsh_enum
from tj_scaner.dns_source import dns_enum
from tj_scaner.verifier import verify_subdomains
from tj_scaner.exporter import export_results

console = Console()

def banner():
    console.print(r"""[bold cyan]
████████╗     ██╗      ███████╗ ██████╗  █████╗ ███╗   ██╗███████╗██████╗ 
╚══██╔══╝     ██║      ██╔════╝██╔════╝ ██╔══██╗████╗  ██║██╔════╝██╔══██╗
   ██║        ██║      █████╗  ██║  ███╗███████║██╔██╗ ██║█████╗  ██████╔╝
   ██║        ██║      ██╔══╝  ██║   ██║██╔══██║██║╚██╗██║██╔══╝  ██╔══██╗
   ██║        ███████╗ ███████╗╚██████╔╝██║  ██║██║ ╚████║███████╗██║  ██║
   ╚═╝        ╚══════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝

   ░█▀▀▀█ ░█▀▀▀█ ░█▀▀▀ ░█▀▀▀ ░█▄─░█ ░█▀▀▀ ░█▀▀▀█ ░█▀▀▀█
   ░█──░█ ░█──░█ ░█▀▀▀ ░█▀▀▀ ░█░█░█ ░█▀▀▀ ░█──░█ ░█──░█
   ░█▄▄▄█ ░█▄▄▄█ ░█▄▄▄ ░█▄▄▄ ░█──▀█ ░█▄▄▄ ░█▄▄▄█ ░█▄▄▄█

      ⚡ TJ-Scaner | Passive Subdomain Scanner
[/bold cyan]""")

def main():
    banner()
    parser = argparse.ArgumentParser()
    parser.add_argument("-d","--domain",required=True)
    parser.add_argument("-o","--output",choices=["txt","json","csv"],default="txt")
    parser.add_argument("--verify",action="store_true")
    args = parser.parse_args()

    domain = validate_domain(args.domain)
    results = set()

    with Progress(SpinnerColumn(), TextColumn("[green]{task.description}")) as progress:
        task = progress.add_task("Enumerating subdomains...", total=3)
        results.update(censys_enum(domain)); progress.advance(task)
        results.update(crtsh_enum(domain)); progress.advance(task)
        results.update(dns_enum(domain)); progress.advance(task)

    results = sorted(results)
    if args.verify:
        results = verify_subdomains(results)

    export_results(results, args.output)

if __name__ == "__main__":
    main()
