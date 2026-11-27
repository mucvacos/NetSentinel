import ipaddress, socket, subprocess, re


def local_ip_router_found():

    ipconfig_output = subprocess.check_output(["ipconfig"], text=True)
    match = re.search(r"Default Gateway.*?:\s*(\d+\.\d+\.\d+\.\d+)", ipconfig_output)
    if match:
        return match.group(1)
    

def check_local_network(ip):

    ping_local = subprocess.check_output(["ping", ip], text=True)
    line_packets = [l for l in ping_local.splitlines() if "Packets" in l][0]
    parts_line_packets = line_packets.split(",")
    sent = int(parts_line_packets[0].split()[3])
    received = int(parts_line_packets[1].split()[2])
    lost = int(parts_line_packets[2].split()[2])
    print(f"Sent = {sent}, Received = {received}, Lost = {lost}")

print("Hi, what ip you want ping?")
app_work = True
while app_work:
    user_choose = int(input("Write 1 if you want check you router, 2 if other ip or 3 if you want close app - "))
    if user_choose == 1:
        check_local_network(local_ip_router_found())
    elif user_choose == 2:
        user_ip_input = input("Write ip what you want check - ")
        try:
            check_local_network(user_ip_input)
        except:
            print("Something wrong, try again")
    elif user_choose == 3:
        print("See you next time, Bye!")
        input("Push Enter to close")
        app_work = False
    else:
        print("Please write 1,2 or 3")