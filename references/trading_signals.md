# XAU-Guard: Trading Signal Reference

This document defines the volatility thresholds and safety protocols for autonomous USDC management.

## 1. Volatility Thresholds

| Asset | Signal Level | Action | Threshold (5m Change) |
|-------|--------------|--------|------------------------|
| XAUUSD | Level 1 (Caution) | Notify Human | > 0.5% |
| XAUUSD | Level 2 (Critical) | Move 50% USDC to Vault | > 1.2% |
| BTCUSD | Level 1 (Caution) | Notify Human | > 2.0% |
| BTCUSD | Level 2 (Critical) | Move 50% USDC to Vault | > 4.5% |

## 2. Safety Haven (Vault)

- **Testnet Network:** Base Sepolia
- **USDC Address:** `0x036CbD53842c5426634e7929541eC2318f3dCF7e`
- **Safe Vault Address:** `0x742d35Cc6634C0532925a3b844Bc454e4438f44e` (Nexus-Pay Budget Controller or similar)

## 3. Autonomous Decision Tree

1. **Monitor:** Continuous sweep of 5-minute price deltas via TradingView/CoinGecko.
2. **Detection:** If delta > Threshold, trigger Signal.
3. **Execution:**
   - If Level 1: Send high-priority alert to WhatsApp/Telegram.
   - If Level 2: Execute `trigger_safety_move.py` and notify human immediately.
