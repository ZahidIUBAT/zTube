#!/usr/bin/env python3
"""Verify the public APK signer against an exported configured-key certificate and optional pin."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def signer_digest(output):
    signers = re.findall(r'^(?:Signer[^\r\n]*|V[1-4] Signer:) certificate SHA-256 digest: ([0-9a-fA-F]{64})[ \t]*$', output, re.M)
    if not signers or len(set(value.lower() for value in signers)) != 1:
        lines = [line for line in output.splitlines() if 'certificate SHA-256' in line]
        raise ValueError('Expected one distinct APK signer certificate; public digest lines: ' + repr(lines))
    return signers[0].lower()


def verify_pin(actual, pin):
    pin = pin.strip().lower()
    if pin and (not re.fullmatch(r'[0-9a-f]{64}', pin) or pin != actual):
        raise ValueError('APK signing certificate does not match the pinned baseline')


def main():
    apk, cert, apksigner, destination = map(Path, sys.argv[1:5])
    result = subprocess.run([str(apksigner), 'verify', '--verbose', '--print-certs', str(apk)],
                            check=True, capture_output=True, text=True)
    actual = signer_digest(result.stdout)
    configured = hashlib.sha256(cert.read_bytes()).hexdigest()
    if actual != configured:
        raise ValueError('APK signer differs from configured release-key certificate')
    pin_file = Path('.github/release-signing.sha256')
    pin = pin_file.read_text().strip() if pin_file.exists() else ''
    verify_pin(actual, pin)
    report = {'package': 'com.zahid.ztube', 'version': os.environ['VERSION_NAME'],
              'version_code': int(os.environ['VERSION_CODE']), 'apk': apk.name,
              'apk_sha256': hashlib.sha256(apk.read_bytes()).hexdigest(),
              'signer_sha256': actual, 'configured_key_matches': True, 'baseline_pin_matches': bool(pin)}
    destination.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
