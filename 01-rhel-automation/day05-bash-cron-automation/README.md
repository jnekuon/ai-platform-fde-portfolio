# Day 5: Bash Automation & Scheduled Node Auditing (`cron`)

## Objective
Build a defensive Bash health and security auditing script (`fde-node-audit.sh`) using `set -euo pipefail`, service loops, and exit-code checks, and automate execution via `cron`.

## Key Commands & Verification
- Implemented `fde-node-audit.sh` to validate SELinux mode, `sshd`, `firewalld`, `fde-ai-worker`, and root storage usage.
- Scheduled automated execution every 2 minutes via user `crontab`.
- Verified non-interactive scheduled runs in `/tmp/fde-node-audit.log`.
