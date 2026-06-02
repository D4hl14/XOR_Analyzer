# XOR_Analyzer
A lightweight CLI Python tool for Known-Plaintext Attack (KPA) analysis using byte-by-byte XOR operations.
---
# Known-Plaintext XOR Analyzer

A lightweight, zero-dependency Python command-line utility designed for cryptographic auditing and security validation. This tool conducts a **Known-Plaintext Attack (KPA)** by executing a byte-by-byte XOR operation between a known original file (plaintext) and its encrypted counterpart (ciphertext) to reconstruct the potential key stream or uncover structural pattern leakage.

---

## Features

* **CLI Argument Driven:** Accept file paths directly through terminal arguments for seamless automation.
* **Stream-Based Processing:** Reads and processes files byte-by-byte, making it highly memory-efficient when handling large multimedia files (like video samples) without draining RAM.
* **Error Handling:** Robust validation checks to ensure input files exist before processing starts.

---

## Prerequisites

* Python 3.x installed on your environment.

---

## Usage

Execute the script from your terminal by supplying the plaintext file, the ciphertext file, and the target output path for the extracted key file:

```bash
python xor_analyzer.py <plaintext_file> <ciphertext_file> <output_file>
