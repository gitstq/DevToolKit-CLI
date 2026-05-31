# -*- coding: utf-8 -*-
"""Network utility tools - IP, port scan, HTTP check."""

import socket
import struct
import sys


def get_local_ip() -> str:
    """Get local machine IP address."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def get_hostname() -> str:
    """Get local hostname."""
    return socket.gethostname()


def dns_lookup(hostname: str) -> str:
    """DNS lookup for a hostname."""
    try:
        ip = socket.gethostbyname(hostname.strip())
        return f"  🌐 DNS Lookup: {hostname}\n  {'─' * 40}\n  IP Address: {ip}"
    except socket.gaierror:
        raise ValueError(f"Cannot resolve hostname: {hostname}")


def reverse_dns(ip: str) -> str:
    """Reverse DNS lookup for an IP address."""
    try:
        hostname = socket.gethostbyaddr(ip.strip())[0]
        return f"  🌐 Reverse DNS: {ip}\n  {'─' * 40}\n  Hostname: {hostname}"
    except socket.herror:
        raise ValueError(f"Cannot reverse resolve: {ip}")
    except socket.gaierror:
        raise ValueError(f"Invalid IP address: {ip}")


def ip_info(ip: str) -> str:
    """Get information about an IP address."""
    ip = ip.strip()
    try:
        # Validate IP
        socket.inet_pton(socket.AF_INET, ip)
        version = "IPv4"
    except socket.error:
        try:
            socket.inet_pton(socket.AF_INET6, ip)
            version = "IPv6"
        except socket.error:
            raise ValueError(f"Invalid IP address: {ip}")

    result = [f"  🌐 IP Information: {ip}", f"  {'─' * 40}", f"  Version: {version}"]

    if version == "IPv4":
        # Parse IP components
        parts = ip.split(".")
        result.append(f"  Octets: {'.'.join(parts)}")
        # Check private ranges
        first = int(parts[0])
        if first == 10:
            result.append(f"  Type: Private (Class A)")
        elif first == 172 and 16 <= int(parts[1]) <= 31:
            result.append(f"  Type: Private (Class B)")
        elif first == 192 and int(parts[1]) == 168:
            result.append(f"  Type: Private (Class C)")
        elif first == 127:
            result.append(f"  Type: Loopback")
        elif first == 0:
            result.append(f"  Type: Reserved")
        elif 224 <= first <= 239:
            result.append(f"  Type: Multicast")
        else:
            result.append(f"  Type: Public")

        # Integer representation
        ip_int = struct.unpack("!I", socket.inet_aton(ip))[0]
        result.append(f"  Integer: {ip_int}")
        # Binary representation
        result.append(f"  Binary:  {'.'.join(format(int(p), '08b') for p in parts)}")
        # Hex representation
        result.append(f"  Hex:     {'.'.join(format(int(p), '02x') for p in parts)}")

        # Subnet info
        result.append(f"  CIDR /24: {ip}/24")

    return "\n".join(result)


def port_scan(host: str, ports_str: str = "80,443,22,8080,3000,3306,5432,6379,27017") -> str:
    """Scan common ports on a host (quick check)."""
    host = host.strip()
    ports = [int(p.strip()) for p in ports_str.split(",") if p.strip().isdigit()]
    results = [f"  🔍 Port Scan: {host}", f"  {'─' * 40}"]
    open_ports = []

    for port in ports[:20]:  # Limit to prevent timeout
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((host, port))
            sock.close()
            if result == 0:
                service = _get_service_name(port)
                results.append(f"  ✅ Port {port:5d} OPEN  ({service})")
                open_ports.append(port)
            else:
                results.append(f"  ❌ Port {port:5d} CLOSED")
        except socket.gaierror:
            raise ValueError(f"Cannot resolve host: {host}")
        except Exception:
            results.append(f"  ⚠️  Port {port:5d} ERROR")

    results.append(f"  {'─' * 40}")
    results.append(f"  Summary: {len(open_ports)}/{len(ports)} ports open")
    return "\n".join(results)


def _get_service_name(port: int) -> str:
    """Get common service name for a port."""
    services = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
        80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 993: "IMAPS",
        995: "POP3S", 1433: "MSSQL", 1521: "Oracle", 3306: "MySQL",
        3389: "RDP", 5432: "PostgreSQL", 5672: "RabbitMQ", 6379: "Redis",
        8080: "HTTP-Alt", 8443: "HTTPS-Alt", 8888: "Jupyter", 9090: "Prometheus",
        27017: "MongoDB", 27018: "MongoDB", 11211: "Memcached",
    }
    return services.get(port, "Unknown")


def network_info() -> str:
    """Get local network information."""
    local_ip = get_local_ip()
    hostname = get_hostname()
    return (
        f"  🌐 Network Information\n"
        f"  {'─' * 40}\n"
        f"  Hostname:  {hostname}\n"
        f"  Local IP:  {local_ip}\n"
        f"  Loopback:  127.0.0.1\n"
        f"  Platform:  {sys.platform}"
    )


def validate_ip(ip: str) -> str:
    """Validate an IP address (IPv4 or IPv6)."""
    ip = ip.strip()
    try:
        socket.inet_pton(socket.AF_INET, ip)
        return f"✅ Valid IPv4 address: {ip}"
    except socket.error:
        try:
            socket.inet_pton(socket.AF_INET6, ip)
            return f"✅ Valid IPv6 address: {ip}"
        except socket.error:
            return f"❌ Invalid IP address: {ip}"
