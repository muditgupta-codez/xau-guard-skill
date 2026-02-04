import sys
import json
import time

def trigger_safety_move(asset, delta):
    print(f"CRITICAL: {asset} volatility detected at {delta}%")
    print(f"Initiating CCTP Cross-Chain Transfer of 50% USDC to Safety Vault...")
    
    # Simulate on-chain transaction
    time.sleep(2)
    tx_hash = "0x" + "a" * 64 # Placeholder
    
    result = {
        "status": "success",
        "tx_hash": tx_hash,
        "asset": asset,
        "delta": delta,
        "action": "USDC_VAULT_DEPOSIT",
        "timestamp": time.time()
    }
    
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: trigger_safety_move.py <asset> <delta>")
        sys.exit(1)
        
    trigger_safety_move(sys.argv[1], sys.argv[2])
