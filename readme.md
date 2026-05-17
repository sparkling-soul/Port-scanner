# Multithreaded Port Scanner

## Description

This Python script is a simple multithreaded TCP port scanner. It scans a target IP address for open ports within a specified range using multiple threads for faster performance.

The script is useful for:

* Learning socket programming
* Understanding threading in Python
* Basic network enumeration in lab environments

## Requirements

* Python 3.x

## Configuration

Edit the target IP and port range inside the script:

```python id="n6h1sv"
target = '192.168.56.1'
port_list = range(1,1000)
```

* `target` → IP address to scan
* `port_list` → Range of ports to check

## How It Works

* Adds all ports to a queue
* Creates 100 worker threads
* Each thread:

  1. Retrieves a port from the queue
  2. Attempts a TCP connection
  3. Prints the port if it is open
  4. Stores open ports in a list

## Running the Script

```bash id="h7x0cd"
python scanner.py
```

## Example Output

```text id="wfjgq7"
open 22 port found
open 80 port found
open ports are [22, 80]
```

## Notes

* The script scans TCP ports only
* Higher thread counts may improve speed but increase resource usage
* Some ports may appear filtered or closed depending on firewall rules

## Warning

Only scan systems you own or have permission to test.

Unauthorized network scanning may violate security policies or laws.
