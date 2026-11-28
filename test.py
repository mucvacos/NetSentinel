import subprocess, ipaddress, re, socket

ip = socket.getaddrinfo('ipv6-test.com', None)
ip = str(ip)
ip_version = ip.find('AddressFamily.AF_INET6')
print(ip)
print(ip_version)