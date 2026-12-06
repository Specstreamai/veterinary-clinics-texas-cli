# veterinary-clinics-texas-cli

Python CLI and 50 row verified zero PII sample for **Veterinary Clinics in Texas, United States** (3,615 commercial records in the full SpecStream CSV dataset).

## Quick start

```bash
python3 cli.py --limit 10
python3 cli.py --search "inc"
python3 cli.py --live-search "veterinary clinics"
```

## Full dataset

| Field | Value |
| :--- | :--- |
| Full row count | 3,615 commercial records |
| Columns | Business Name, Category, City, Region, Country, Website, Status, Confidence, Source |
| One time CSV price | $49 (or $49/mo Pro Pass) |
| Live dataset page | https://specstream.ai/data/global-business-lists/veterinary-clinics-in-texas-united-states |
| Markdown twin | https://specstream.ai/data/global-business-lists/veterinary-clinics-in-texas-united-states.md |
| Direct Stripe checkout | https://specstream.ai/v1/data/lists/checkout?page=%2Fdata%2Fglobal-business-lists%2Fveterinary-clinics-in-texas-united-states&plan=list |
| Hosted MCP server | https://api.specstream.ai/mcp?tools=lists |

## License

MIT License. Sample rows contain public commercial business metadata only with zero personal contact data.
