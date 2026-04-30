# estate-planning

Estate-planning intake + per-state checklist generator. Tells you
which documents you need, which require witnesses + notarization,
and what self-check questions to ask before booking the attorney.

⚠️ NOT legal advice — output is a starting checklist for working with
a licensed estate-planning attorney.

## Pricing

- $39 one-shot personalized checklist (PDF download)
- $99 + monthly check-in reminder
- $799 concierge — we coordinate with your attorney to deliver everything

## Run

```powershell
cd C:\openclaw-products\estate-planning
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

estate list-docs --state California --has-minor-children --estate-value-usd 1500000
```

## Roadmap
- [ ] All-50-states coverage (currently DE, CA, FL, TX core)
- [ ] PDF export
- [ ] Attorney-finder integration (referral fees from estate planners)
- [ ] Annual review reminder cron
