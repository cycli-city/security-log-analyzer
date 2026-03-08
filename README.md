# Security Log Analyzer

A Python-based security monitoring tool that analyzes authentication logs to detect brute-force login attacks.

## Features

- Real-time log monitoring
- Detection of repeated failed login attempts
- Brute-force attack detection
- Security alert generation

## Technologies

Python  
Regex  
Log Parsing  

## How it Works

1. The log monitor continuously reads system logs.
2. The detector extracts IP addresses from failed login attempts.
3. If failed attempts exceed a threshold, the system generates an alert.

## Example Detection

SECURITY ALERT
Possible brute force attack detected
Attacker IP: 192.168.1.25
Failed attempts: 5