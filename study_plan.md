# Linux Essentials for Backend Engineers

## Learning Rules

- Practical labs only; no standalone theory.
- Explain what and why during practical steps.
- Cover only essential concepts and common tasks.
- Keep explanations extremely concise.
- Reuse the existing FastAPI application.
- Use ubuntu-lab as the single source of truth.

## Lab 04 — Packages, Processes & Networking

Duration: 45–60 minutes
Environment: Docker-based Ubuntu

Tasks:

- Install, update and remove packages using apt.
- Understand apt vs pip.
- Run processes in foreground and background.
- Find running processes and their PIDs.
- Stop processes using kill.
- Understand IP addresses and ports.
- Compare 127.0.0.1 and 0.0.0.0.
- Check listening ports and HTTP connectivity.
- Check DNS resolution.
- Diagnose a port conflict.

Commands:
apt, ps, kill, jobs, fg, bg, ip, ss, curl, dig

## Lab 05 — Services & Application Deployment

Duration: 45–60 minutes
Environment: Ubuntu VM or VPS

Tasks:

- Run FastAPI as a non-root user.
- Configure environment variables.
- Create a basic systemd service.
- Start, stop, restart and check service status.
- Enable automatic startup and restart.
- Configure a basic Nginx reverse proxy.
- Read application logs.
- Diagnose and fix a failed service.

Commands:
systemctl, journalctl, nginx, curl

## Lab 06 — Monitoring & Maintenance

Duration: 30–45 minutes
Environment: Reuse Lab 05

Tasks:

- Check CPU and memory usage.
- Check available disk space.
- Find large files and directories.
- Identify resource-consuming processes.
- Read and follow log files.
- Schedule a simple task using cron.
- Diagnose a basic application failure.

Commands:
top, free, df, du, tail, journalctl, crontab

## Completion Criteria

- Manage packages, processes and services.
- Understand basic networking and ports.
- Deploy and run a backend application.
- Inspect logs and system resources.
- Troubleshoot common Linux problems.

After completing these labs, continue learning Linux
through real backend projects rather than standalone courses.
