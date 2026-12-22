# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| 0.1.x (latest) | ✅ |
| < 0.1 | ❌ |

## Reporting a Vulnerability

If you discover a security vulnerability in DesignPilot, please report it responsibly:

1. **Do not** open a public issue for security vulnerabilities.
2. Email the maintainers directly or use GitHub's private vulnerability reporting if enabled.
3. Include: description of the vulnerability, steps to reproduce, potential impact, and suggested fix if any.

## What to Report

- Security issues in the Python scripts (e.g., path traversal, command injection, unsafe file handling).
- Content that could cause harm when loaded by an agent (prompt injection patterns in knowledge files).
- License or attribution problems.

## Scope Notes

DesignPilot is a collection of markdown files and lightweight Python scripts. It has no server, no backend, and no telemetry. The scripts use only the Python standard library and process local files — they do not make network requests or execute arbitrary code from scanned files.
