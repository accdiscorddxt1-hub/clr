#!/usr/bin/env python3
import os
import time
import subprocess

def clean_ram_global():
    # Dọn cache RAM, giải phóng memory
    os.system('sync && echo 3 > /proc/sys/vm/drop_caches 2>/dev/null')
    subprocess.run(['swapoff', '-a'], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    subprocess.run(['swapon', '-a'], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)

def clean_cpu():
    # Chỉ giảm CPU bằng cách dọn process rác nhẹ, không kill project của sếp
    # Giảm priority các process ngốn CPU (không kill)
    os.system('renice +10 -p $(pgrep -f ".*") 2>/dev/null')
    # Dọn log cache, temp
    os.system('find /tmp -type f -atime +1 -delete 2>/dev/null')
    os.system('find /var/tmp -type f -atime +1 -delete 2>/dev/null')

def main():
    while True:
        clean_ram_global()
        clean_cpu()
        time.sleep(3)

if __name__ == '__main__':
    main()
