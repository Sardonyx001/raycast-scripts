#!/usr/bin/env python3

# Required parameters:
# @raycast.schemaVersion 1
# @raycast.title strlen
# @raycast.mode compact

# Optional parameters:
# @raycast.icon 🤖
# @raycast.packageName utils
# @raycast.argument1 { "type": "text", "placeholder": "Enter text" }

# Documentation:
# @raycast.description String Length
# @raycast.author jamel_eddine_lassoued
# @raycast.authorURL https://raycast.com/jamel_eddine_lassoued

import sys

print(len(sys.argv[1]))
