#!/bin/bash
set -euo pipefail

LOG_FILE="/tmp/fde-node-audit.log"
TIMESTAMP=$(date -Iseconds)
SERVICES=("sshd" "firewalld" "fde-ai-worker")

{
  echo "=========================================="
  echo "FDE AI Node Audit Report - $TIMESTAMP"
  echo "Hostname: $(hostname)"
  echo "=========================================="

  # 1. Check SELinux Mode
  SELINUX_MODE=$(getenforce)
  echo "[SECURITY] SELinux Mode: $SELINUX_MODE"

  # 2. Check Critical Services via Loop
  for svc in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$svc"; then
      echo "[SERVICE]  $svc: ACTIVE"
    else
      echo "[ALERT]    $svc: INACTIVE"
    fi
  done

  # 3. Check Root Disk Usage (%)
  DISK_USAGE=$(df -h / | awk 'NR==2 {print $5}')
  echo "[STORAGE]  Root (/) Disk Usage: $DISK_USAGE"
  echo ""
} >> "$LOG_FILE"
