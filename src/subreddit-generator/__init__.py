#!/usr/bin/env python

# SPDX-FileCopyrightText: 2026 Dan <https://github.com/DanWaLes>
#
# SPDX-License-Identifier: MIT

# https://docs.python.org/3/library/tomllib.html#module-tomllib
# https://toml.io/en/v1.1.0
# https://codebeautify.org/toml-validator

import tomllib
from pathlib import Path

output_dir = Path(__file__).resolve().parent / 'output'
output_dir.mkdir(parents=True, exist_ok=True)

with open('subreddits.txt', 'r') as f:
	subreddits = [line.rstrip('\n') for line in f]

with open('rules.toml', 'rb') as f:
	rules = tomllib.load(f)

files = {}

for rule in rules['rules']:
	file_name = rule['file'];

	if not (file_name in files):
		files[file_name] = ''

	files[file_name] += rule['desc'] + '\n'

	for part in rule['parts']:
		if 'txt' in part:
			files[file_name] += part['txt']
		elif 'subreddits' in part:
			files[file_name] += part['subreddits'].join(subreddits)

	files[file_name] += '\n'

for file_name, rules in files.items():
	with open(output_dir / file_name, 'w') as f:
		f.write(rules)
