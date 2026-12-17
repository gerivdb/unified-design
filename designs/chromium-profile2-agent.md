# Design/Engineering — chromium-profile2-agent
# Lifecycle.Start : conception du citizen de lancement Profil 2 Chromium

entity:
  name: "chromium-profile2-agent"
  type: "citizen"
  layer: L3-CITIZENS
  repo: "gerivdb/GOVERNANCE-HUB"

implementation:
  launch_script: "D:\DO\WEB\TOOLS\L3-CITIZENS\CITIZENS\chromium-profile2-agent\open_profile2.ps1"
  cdp_port: 9222
  profile_directory: "Profile 2"
  user_data_dir: "C:\Users\GG\AppData\Local\Chromium\User Data"
  flags:
    - "--remote-debugging-port=9222"
    - "--remote-allow-origins=*"
    - "--no-first-run"
    - "--disable-features=AutoDeElevate"

healthcheck:
  endpoint: "http://127.0.0.1:9222/json/version"
  expected_status: 200

relations:
  upstream:
    - GOVERNANCE-HUB
  downstream:
    - chromium-extension-manager
    - chromium-extension-lifecycle-manager
