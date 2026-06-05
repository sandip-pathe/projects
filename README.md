# This is a coding practice repo!

>>dice-game.py: Its a multiplayer game, evryone gets a turn. When you get a turn you roll a die, you get a number from 1 to 6. If you get anything other than one then it get adds up in your score, which is intially set to zero. you can decide as much rolls as you want but if you get 1 the score becomes zero. the max score is 55 whoever hits 51 fist will be the # Winner

>>prime-number.py: It is the code to check if the number is prime, sys.argv[]

>>sumOfNaturalNumber: func to return the sum of 1st n natural numbers


## Scheduled cloud automations

This repo includes a GitHub Actions workflow that runs in GitHub's cloud environment every day at **09:00 UTC**. The workflow can also be started manually from the GitHub Actions tab with **Run workflow**.

Configured automation tasks live in `scripts/run_automations.py`. To add more scheduled tasks, add another `Automation(...)` entry to the `AUTOMATIONS` tuple.

The workflow definition is in `.github/workflows/scheduled-automations.yml`. To change the scheduled time, edit the cron expression under `on.schedule`.
