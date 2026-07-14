#!/bin/bash
# Restarts the tiny_web_app HTTP service on port 8080.
set -u

pkill -f "python3 /app/app.py" 2>/dev/null || true
sleep 0.5

nohup python3 /app/app.py > /var/log/app.log 2>&1 &

for _ in $(seq 1 20); do
    if curl -sf http://localhost:8080/ > /dev/null 2>&1; then
        echo "tiny_web_app is up on port 8080"
        exit 0
    fi
    sleep 0.5
done

echo "tiny_web_app failed to start — see /var/log/app.log"
exit 1
