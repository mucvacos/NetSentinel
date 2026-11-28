import ipaddress, socket, subprocess, re


def local_ip_router_found():

    ipconfig_output = subprocess.check_output(["ipconfig"], text=True)
    match = re.search(r"Default Gateway.*?:\s*(\d+\.\d+\.\d+\.\d+)", ipconfig_output)
    if match:
        return match.group(1)
    
def check_ip_ping(ip):
    
    check_ip = str(ipaddress.ip_address(ip))
    ip_version = ipaddress.ip_network(ip).version
    if ip_version == 4:
        try:
            ping_output = subprocess.check_output(["ping", check_ip], text=True, timeout=10)
            line_packets = [l for l in ping_output.splitlines() if "Packets" in l][0]
            parts_line_packets = line_packets.split(",")
            sent = int(parts_line_packets[0].split()[3])
            received = int(parts_line_packets[1].split()[2])
            lost = int(parts_line_packets[2].split()[2])
            print(f"Sent = {sent}, Received = {received}, Lost = {lost}")
        except subprocess.TimeoutExpired:
            print("timeout")
            return False
    else:
        ipconfig_output = subprocess.check_output(["ipconfig"], text=True)
        ipv6_extract = r'\b[0-9a-fA-F]{0,4}(?::[0-9a-fA-F]{0,4}){2,7}\b'
        found = re.findall(ipv6_extract, ipconfig_output)
        for ip_found in found:
            if ipaddress.ip_network(ip_found).is_global:
                try:
                    ping_output= subprocess.check_output(["ping", check_ip], text=True, timeout=10)
                    line_packets = [l for l in ping_output.splitlines() if "Packets" in l][0]
                    parts_line_packets = line_packets.split(",")
                    sent = int(parts_line_packets[0].split()[3])
                    received = int(parts_line_packets[1].split()[2])
                    lost = int(parts_line_packets[2].split()[2])
                    print(f"Sent = {sent}, Received = {received}, Lost = {lost}")
                except subprocess.TimeoutExpired:
                    print("timeout")
                    return False
            else:
                print("You don't have IPv6")
                return False
                    


print("Hi, what ip you want ping?")


while True:
    try:
        user_choose = int(input("Write 1 if you want check you router, 2 if other ip or 3 if you want close app - "))
    except ValueError:
        print("Please write 1, 2 or 3")
        continue
    except Exception as e:
        print("Something wrong, try again") 
        print(e)
        continue
    if user_choose == 1:
        check_ip_ping(local_ip_router_found())
    elif user_choose == 2:
        user_ip_input = input("Write ip what you want check - ")
        try:
            result = check_ip_ping(user_ip_input)
            if result == False:
                continue
        except ValueError:
            print("Please write correct ip")
            continue
        except Exception as e: 
            print("Something wrong, try again")
            print(e)
    elif user_choose == 3:
        print("See you next time, Bye!")
        input("Push Enter to close")
        break
    else:
        print("Please write 1,2 or 3")