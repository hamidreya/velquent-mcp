# velquent CLI

Large one-hour open-interest changes on Hyperliquid perpetuals, from [Velquent](https://velquent.com/moves/oi/)'s published reports.

Recorded events, published after they happened. Not live data. No account, no key, Python 3.8+, standard library only.

```
curl -O https://raw.githubusercontent.com/hamidreya/velquent-mcp/main/cli/velquent.py
python3 velquent.py --min 8
python3 velquent.py --coin BTC --format json
python3 velquent.py --limit 50 --format csv > moves.csv
```

The feed holds only the most recent reports, so this is not a history API.

Using an AI assistant? The same reports are available over MCP: `https://velquent.com/mcp`.

General information, not investment advice.
