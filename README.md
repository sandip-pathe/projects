# This is Experimetal/Playgrounbd repo.

>>file uploads: Images as image hosting

>>Run automation in Chtgapt Codex cloud

>>other experiments


## Scheduled cloud automations

This repo includes a GitHub Actions workflow that runs in GitHub's cloud environment every day at **09:00 UTC**. The workflow can also be started manually from the GitHub Actions tab with **Run workflow**.

Configured automation tasks live in `scripts/run_automations.py`. To add more scheduled tasks, add another `Automation(...)` entry to the `AUTOMATIONS` tuple.

The workflow definition is in `.github/workflows/scheduled-automations.yml`. To change the scheduled time, edit the cron expression under `on.schedule`.
