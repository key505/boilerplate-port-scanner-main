import socket
from common_ports import ports_and_services


def is_valid_ip(ip):
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for p in parts:
        if not p.isdigit():
            return False
        n = int(p)
        if n < 0 or n > 255:
            return False
    return True


def get_open_ports(target, port_range, verbose=False):
    open_ports = []

    original_target = target

    target_is_ip = is_valid_ip(target)

    # Caso 1: IP válida
    if target_is_ip:
        ip = target

    # Caso 2: parece IP pero inválida
    elif target.count('.') == 3:
        return "Error: Invalid IP address"

    # Caso 3: hostname
    else:
        try:
            ip = socket.gethostbyname(target)
        except socket.gaierror:
            return "Error: Invalid hostname"

    # Escaneo
    for port in range(port_range[0], port_range[1] + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            if s.connect_ex((ip, port)) == 0:
                open_ports.append(port)

    # modo normal
    if not verbose:
        return open_ports

    if target_is_ip:
        try:
            hostname = socket.gethostbyaddr(ip)[0]
            display_name = f"{hostname} ({ip})"
        except socket.herror:
            display_name = ip
    else:
        display_name = f"{original_target} ({ip})"

    result = f"Open ports for {display_name}\n"
    result += "PORT     SERVICE"

    for port in open_ports:
        service = ports_and_services.get(port, "unknown")
        result += f"\n{str(port).ljust(9)}{service}"

    return result