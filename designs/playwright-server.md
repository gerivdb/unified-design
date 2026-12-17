# Design/Engineering — playwright-server

entity:
  name: "playwright-server"
  type: "citizen"
  layer: L3-CITIZENS

implementation:
  launch_script: "D:\DO\WEB\TOOLS\L3-CITIZENS\CITIZENS\playwright-server\start.ps1"
  port: 19988

relations:
  upstream:
    - chromium-profile2-agent
  downstream:
    - chromium-extension-manager
