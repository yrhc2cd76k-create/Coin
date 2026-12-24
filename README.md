# Coin Master Intelligence Cloud Agent

Deployment-ready project, not yet deployed. Requires a GitHub account/repository.

1. Upload the entire contents of this folder to a GitHub repository, including `.github/workflows/update.yml`.
2. Enable GitHub Actions and run **Coin Master Agent** manually once.
3. Enable GitHub Pages from the main branch, `/docs` folder, for the mobile dashboard.
4. Add public YouTube channel IDs to `config.json` to discover new uploads via RSS. The agent **only discovers video metadata**, not actual spin outcomes. It does not search all of YouTube.
5. Add verified spin outcomes chronologically to `data/spins.csv`, one spin per row. Use 1 for each symbol that appears, 0 otherwise, and enter the multiplier. Re-run the workflow.
6. Scheduled runs are requested every six hours, subject to GitHub's scheduling availability.

The model fits a discrete Bayesian Weibull with lognormal priors and current right-censoring, and a Beta-Geometric comparison. No outcome is guaranteed. Multiplier counts are descriptive, not proof of causal effects. For automated frame-by-frame video analysis, a separate video processing component and accessible recordings are required. Do not treat discovered video titles as evidence of spins.

Local run: `pip install -r requirements.txt && python agent.py`.
