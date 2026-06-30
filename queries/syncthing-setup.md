# Syncthing Setup Guide

## Your Device ID

\```
KXJNHCV-WECWATG-7Q3ASXD-3BSDKJE-ZZQ5Y4Y-RHM7MRW-EQ75SO4-P3FEGQU
\```

This is your WSL device's Syncthing ID. Share this with other devices to pair them.

## Folder Being Synced

\```
/opt/data/cv-graph/
\```

This is the CV Knowledge Graph vault — ~64 markdown files, ~10MB total.

## Tailscale Integration

Your WSL device is on Tailscale at `100.86.137.112`. When adding other devices,
use the Tailscale IP for direct connections (no relays needed):

\```
tcp://100.86.137.112:22000
quic://100.86.137.112:22000
\```

## Adding Your Mac

1. Install Syncthing on macOS: `brew install syncthing`
2. Start it: `syncthing`
3. Open http://127.0.0.1:8384 in your browser
4. Go to **Actions → Settings → Actions → Add Remote Device**
5. Paste your device ID: `KXJNHCV-WECWATG-7Q3ASXD-3BSDKJE-ZZQ5Y4Y-RHM7MRW-EQ75SO4-P3FEGQU`
6. On the WSL side, accept the folder share
7. Set the folder path on Mac to something like `~/cv-graph/`
8. The vault will sync automatically

## Adding Your iPhone

Install **Syncthing-Fork** from the App Store (the official app is discontinued).
1. Open the app
2. Go to **Settings → Add Remote Device**
3. Paste your WSL device ID
4. Accept the folder share on WSL
5. The vault will be available on your iPhone for viewing in Obsidian

## Viewing in Obsidian

On any device:
1. Install Obsidian
2. Open the synced folder as a vault
3. Use **Graph View** to see the full knowledge graph
4. Use **Backlinks** (right sidebar) to see connections between pages

## Managing Syncthing on WSL

\```bash
# Start (run from /tmp/syncthing-linux-amd64-v1.28.0/)
./syncthing --home=/opt/data/Syncthing

# Check status
curl -s http://127.0.0.1:8384/rest/system | python3 -m json.tool

# Web GUI
http://127.0.0.1:8384
\```

## Auto-Start

To auto-start Syncthing on WSL boot, add to `~/.bashrc` or create a systemd service:

\```bash
# In ~/.bashrc
nohup /tmp/syncthing-linux-amd64-v1.28.0/syncthing --home=/opt/data/Syncthing --no-browser > /dev/null 2>&1 &
\```
