# Design/Engineering — chromium-extension-manager

entity:
  name: "chromium-extension-manager"
  type: "citizen"
  layer: L3-CITIZENS

implementation:
  launch_script: "D:\DO\WEB\TOOLS\L3-CITIZENS\CITIZENS\chromium-extension-manager\manage_extensions.ps1"
  cdp_port: 9222

relations:
  upstream:
    - chromium-profile2-agent
  downstream:
    - chromium-extension-lifecycle-manager
    - chromium-embedded-extensions-registry
