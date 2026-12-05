#!/usr/bin/env python3
"""Apply candidate 1 to comms.json frequencies choice label+hint."""

import json
from pathlib import Path

import os
path = Path(os.environ.get('HERMES_KANBAN_WORKSPACE', '/c/Users/Tom/AppData/Local/hermes/profiles/office/cache/scratch/lb-phase1')) / 'content' / 'topics' / 'comms.json'
if not path.exists():
    # Try direct absolute path as fallback
    path = Path('/c/Users/Tom/AppData/Local/hermes/profiles/office/cache/scratch/lb-phase1/content/topics/comms.json')
data = json.loads(path.read_text(encoding='utf-8'))

# Find frequencies choice
for c in data['choices']:
    if c['id'] == 'frequencies':
        # Candidate 1: label and hint with 'transmit'
        c['label'] = 'NOAA weather, GMRS, FRS, CB \u2014 what can I transmit?'
        c['hint'] = 'Ham transmit, NOAA weather, GMRS, FRS, CB'
        print(f"Old label: {c['label']}")
        break

# Show the new values
freq_choice = [c for c in data['choices'] if c['id'] == 'frequencies'][0]
print(f"New label: {freq_choice['label']}")
print(f"New hint:  {freq_choice['hint']}")

# Write back with ensure_ascii=True, indent=1, LF
content = json.dumps(data, indent=1, ensure_ascii=True) + '\n'
# Replace CRLF with LF if needed
content = content.replace('\r\n', '\n')
path.write_bytes(content.encode('utf-8'))
print(f"Wrote {len(content)} bytes to {path}")
