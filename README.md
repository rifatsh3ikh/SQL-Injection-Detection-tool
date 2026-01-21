## SQL Injection Detection Tool
A Python-based CLI tool for detecting potential SQL Injection
vulnerabilities using safe, non-exploit techniques.

## Disclaimer
⚠️This tool is intended for educational purposes and authorized security testing only.
Do NOT use this tool against systems you do not own or have explicit permission to test.
The author is not responsible for misuse.


## Features
- Boolean-based detection
- Time-based (blind) detection
- Parameter auto-discovery
- Severity classification
- Colored CLI output

## Usage
```bash
python scanner.py -u "http://testphp.vulnweb.com/listproducts.php?id=1"
