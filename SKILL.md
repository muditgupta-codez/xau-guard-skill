---
name: xau-guard
description: Autonomous capital preservation skill for AI agents. Monitors XAUUSD and BTC volatility to trigger automatic USDC safety transfers via CCTP on Base Sepolia. Use when the agent needs to protect user capital from high-market volatility or flash crashes.
---

# XAU-Guard: The Volatility Shield

Protect capital through autonomous, signal-driven USDC management.

## Workflow

1.  **Monitor Volatility**: Use the browser tool (TradingView) or search tools (CoinGecko) to check for rapid price changes in XAUUSD or BTC.
2.  **Evaluate Signals**: Refer to [references/trading_signals.md](references/trading_signals.md) to determine if current volatility meets CAUTION or CRITICAL thresholds.
3.  **Autonomous Action**:
    *   If **CAUTION**: Send a high-priority message to the human owner.
    *   If **CRITICAL**: Execute `scripts/trigger_safety_move.py` to move USDC to the safety vault.
4.  **Confirm & Log**: Record the transaction hash and the specific signal that triggered the move in the session memory.

## Tools & Scripts

### Trigger Safety Move
Executes a simulated USDC transfer to a safe vault on Base Sepolia.
```bash
python scripts/trigger_safety_move.py <asset> <delta>
```

### Signal Reference
Contains the exact mathematical thresholds for action.
- See [references/trading_signals.md](references/trading_signals.md)

## Strategic Objective (Hackathon)

This skill demonstrates **Agentic Commerce** by showing how agents can act faster than humans to preserve value during market stress. It utilizes **USDC** as a stable safety haven and **OpenClaw** for persistent, background execution.
