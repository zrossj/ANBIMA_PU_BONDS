#!/bin/bash

set -e

echo "Starting Xvfb.."
Xvfb :99 -screen 0 1920x1080x24 &

echo "Starting the Webhook"
exec python webhook.py
