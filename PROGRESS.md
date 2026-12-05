# Track A Engineering Log (5 Days/Week | 4–5 Hours/Day)

## Phase 1: Intermediate RHEL Linux & Bash Automation (RHCSA Prep)
- [x] Day 1: Git initialization, RHEL 9 repository management, and SELinux-hardened Apache web server on port 8080
- [x] Day 2: Network configuration (`nmcli`), DNS resolution verification (`getent`, `/etc/resolv.conf`), and `firewalld` port 8080 validation
- [x] Day 3: Ed25519 SSH key authentication, `sshd` drop-in hardening (`PermitRootLogin no`, `MaxAuthTries 3`), `firewalld` rich rules, and multi-account GitHub SSH config
- [x] Day 4: SELinux context management (`semanage fcontext`, `restorecon`), custom `systemd` service creation, and `journalctl` log verification
- [x] Day 5: Defensive Bash scripting (`set -euo pipefail`), automated node health/security auditing (`fde-node-audit.sh`), and `cron` scheduling

## Phase 2: Object-Oriented Python for AI Engineering
- [x] Day 1: Python virtual environments (`.venv`), type hints, and OOP `LLMModel` class implementation (`__init__`, `self`, stateful methods)

## DevSecOps Integration & CKS Certification Track (Weeks 11–13)
- [ ] Phase 2 Security Gate: `gitleaks` secret scanning, `bandit` SAST, and `pip-audit` in GitHub Actions
- [ ] Phase 5 Security Gate: `checkov` Terraform IaC scanning and `trivy` container image scanning
- [ ] Weeks 11–13 (CKS Sprint): Cluster hardening, Pod Security Admission, NetworkPolicies, `Falco` runtime security, and Certified Kubernetes Security Specialist (CKS) exam
- [x] Day 2: OOP inheritance (`BaseLLM` parent class, `LocalVLLM` & `CloudLLM` child classes, `super().__init__()`)
