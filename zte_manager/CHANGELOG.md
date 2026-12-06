## 0.8.4
- Remove the unsupported ten-reservation limit from live writes and demo UI.
- Verify the exact complete MAC/IP set after every reservation mutation, including preservation of unrelated entries.
- Show actual saved count without claiming a firmware maximum.

## 0.8.3

- Add an explicitly confirmed fixed 9→10→11 DHCP reservation capacity test with automatic cleanup and independent readback. Regular reservation limit remains 10. No pool changes or reboot.

## 0.8.0

- Add a separate, manual, firmware-gated GET-only B08 `queryAccessPointInfo` route with strict server-side projection. Only four known chip/access-point pairs and bounded non-secret flags, max-station count and known authentication codes can leave the app; SSIDs, passwords, raw records and error bodies are never returned.
- Add an on-demand Wi-Fi preview card for the original main/guest 2.4/5 GHz access-point statuses. Raw 0/1 flags remain labeled as codes, not inferred connectivity. Refresh clears previous one-shot results; no automatic extra Goform reads or changes to write gates.
- Exercise secret-injection, malformed/duplicate responses, firmware mismatch, route GET-only and client escaping in regression tests.

## 0.7.9

- Add an on-demand "Izvorni B08 radio podaci" card in the new mobile-friendly Wi-Fi preview. Distinguish 2.4/5 GHz chip indices proven by original callers; show only selected raw channels/width/mode/region and the radio-module code.
- Nothing is fetched until the user presses its GET-only button; no settings editor or write request is generated. Unrecognized fields are never rendered and radio data is cleared when refreshing the general snapshot.

## 0.7.8

- Introduce explicit, one-shot read-only probes of the two original B08 GET commands `queryWiFiChipAdvancedInfo` and `queryWiFiModuleSwitch` after exact firmware validation.
- Expose only a tiny allowlist of non-secret scalar radio attributes and the un-interpreted Wi-Fi module code. Raw payloads, SSIDs and passwords are never returned. Malformed or unsupported responses remain unknown.
- Do not probe `queryAccessPointInfo` (it may contain passwords), change any router settings, or alter write gates. Existing ordinary status/preview reads are unchanged.

## 0.7.7

- Resolve literal minified getter exports (`getFoo:xy` → `function xy(...)`) rather than expecting only `getFoo:function(...)` in stock `service.js`.
- Report bounded export/definition excerpts and whether each alias was resolved, preserving the v0.7.6 read-only and hash-pinned safety boundary.

## 0.7.6

- Add manual GET-only, firmware- and hash-pinned excerpts for five original B08 service getter definitions, including access-point information, module switch status and advanced radio settings.
- Cap returned source snippets to stay within HA App proxy limits. Missing getters are reported explicitly; changed firmware/asset yields no source. No Goform calls, runnable setter payloads or altered write gates.

## 0.7.5

- Fix Home Assistant's 50 KiB app proxy response limit: the stock Wi-Fi source review now returns one hash-pinned module per request, selected only from a six-name fixed allowlist (`basic`, `main`, `guest`, `advance`, `channel`, `channel_5g`). Invalid names fail before accessing the router.
- Pin both observed channel-module SHA-256 hashes, in addition to the four original SSID/advanced scripts. The unqualified evidence endpoint now returns only the available names, not an oversized source payload.
- All reads remain exact-path GETs with B08 firmware/hash validation. No executable Wi-Fi commands, router changes, or altered write gates.

## 0.7.4

- Add two explicit, fixed-path B08 channel-module GET-only diagnostics (`wifi_channel.js`, `wifi_channel_5g.js`) independent of the 12-file generic scan limit.
- Add a firmware/hash-pinned source-only diagnostic for the four original B08 Wi-Fi callers (`wifi_basic`, `wifi_main`, `wifi_guest`, `wifi_advance`). The four observed hashes must all match before any source is returned; no raw runtime data, credentials or configurable file paths.
- Recognize `WIFI_ADVANCE_SET` and `SET_M_WIFI_INFO` as reference names in static inventory only, with no associated write request. All router settings and write guards unchanged.

## 0.7.3

- Following the observed stock `DEVICE="cpe/MF297D"` and live read-only `opms_wan_mode="PPP"`, the explicit GET-only Wi-Fi scanner now starts at the exact device-specific configuration and `menu_4ggateway` route table as well as the original entry points.
- Follows literal `wifi/…` routes found in that menu as statically served scripts. Same-origin, file/size/time bounds, no Goform requests or configuration changes. Actual support is still unverified.

## 0.7.2

- Extend the pinned source-only review to exact stock `/js/config/config.js` (SHA-256 matched previously) to identify the model and WAN-mode-dependent menu filename. The B08 menu constructs `config/<DEVICE>/<menu_variant>` dynamically, which explains why literal Wi-Fi paths were absent from the initial scan.
- All three asset hashes must match before any source is returned. No Goform writes, runtime configuration edits, or new router GET field probes.

## 0.7.1

- Add a separate, manual, firmware/hash-pinned static source diagnostic for the stock B08 menu and router scripts to inspect dynamic UI routes after the v0.7.0 module scan found no direct Wi-Fi module paths.
- Fixed paths only; two bounded, same-origin GETs, no JavaScript execution, no user configuration, no Goform requests, and no new write capability. Changed assets fail closed without returning partial source.

## 0.7.0

- Add an explicit, focused stock WebUI Wi-Fi module inventory to the read-only **Sustav** panel. Starts only at fixed `/js/config/menu.js`, `/js/router.js`, and `/js/config/config.js` paths, then follows literal Wi-Fi-related static module references.
- Scan uses bounded, same-origin GET requests only. It never executes JavaScript, contacts Goform endpoints, follows external redirects, or exposes raw source/passwords. Only file hashes, module references and allowlisted Wi-Fi parameter names are shown.
- This improves coverage beyond the general WebUI inventory's 12-file limit without implying B08 read/write support. No actual router configuration or write gates changed.

## 0.6.9

- Allow a purely local SSID on/off **draft** for observed `0`/`1` switches. No new write endpoint or Goform send; global guest enablement and per-SSID switches remain distinct.
- Explain exact, known raw security-mode codes without falsely inferring guest protection or WPA3 support. Unknown codes stay unknown.
- Add four non-secret, setter-named **GET candidates** for channel/mode/region/rate with separate failure handling and values-free compatibility export. Their names in original B08 source do not prove readable or writable fields.
- Extend the static-only advanced Wi-Fi contracts for `WIFI_ADVANCE_SET` and `SET_M_WIFI_INFO`. All live router write gates remain unchanged.

## 0.6.8

- Add an evidence-based read-only guest Wi-Fi detail section and expose additional non-secret guest/status keys from the stock A1 B08 getter, on explicit preview refresh only.
- Record the stock getter mapping between main/guest SSIDs and the two chips in a non-sendable catalogue; command-to-network write mapping remains unverified.
- Include these guest fields in privacy-safe presence-only compatibility exports; never export their values. All router writes, DHCP/DNS, live settings and app write gates remain unchanged.

## 0.6.7

- Add a privacy-safe Wi-Fi read compatibility report on the mobile-friendly read-only preview: copy text (with manual iOS fallback) or download JSON.
- Export only fixed field names and presence flags, B08 firmware match, read-failure booleans, and explicit non-write status; never export SSIDs, passwords, raw Wi-Fi values, MAC/IP addresses, or client names.
- Fix malformed device source filter markup. All router controls and DHCP/DNS behaviour are unchanged.

## 0.6.6

- Document reviewed SSID1/SSID2 parameter mappings and separate SET_WIFI_INFO builder variants in a non-sendable catalogue.
- Probe exact non-secret advanced Wi-Fi read keys found in stock B08 service.js; display raw channel/width codes without guessing radio mappings.
- No live write commands added or enabled.

## 0.6.5

- Add a fixed-path, firmware/hash-pinned static Wi-Fi source evidence read for parameter analysis. Unknown assets fail closed.
- No new router writes or changes to live write gates.

## 0.6.4

- Fix static module resolution: apply loader configuration only from observed data-main entry points, not library default objects.
- Regression test covers stock RequireJS default baseUrl preceding the application entry point.

## 0.6.3

- Resolve literal RequireJS path aliases and quoted baseUrl properties; report bounded attempted static paths and statuses for diagnosis.
- Computed path expressions remain unsupported and all write gates remain unchanged.

## 0.6.2

- Extend static inspection to literal RequireJS/AMD dependencies; no execution or computed module resolution.
- Accommodate bundled stock scripts with bounded 1 MiB/file, 2 MiB total and 12-request limits.

## 0.6.1

- On-demand original web UI reference inspection in System: GET-only static HTML/JS, same origin, redirects checked before following, bounded file count/size/time.
- Returns hashes and allowlisted Wi-Fi command/parameter names only, never raw assets or secrets. No JavaScript execution or write-support claims.
- No scan during startup or normal refresh. Dynamic module coverage remains incomplete.

## 0.6.0

- Unified Wi-Fi/LAN device inventory, search, source filters, numeric IP/RSSI sorting and browser-local names.
- Independent source errors and duplicate-IP observations without inferring offline state or confirmed address conflicts.
- Comparison of consecutive successful observations and a 60-sample session LTE signal history; no automatic router polling.
- Targeted reservation read with explicit empty/unsupported/malformed status; no reservation write changes.
- Diagnostic JSON export uses a strict identifier-free allowlist. Drafts expire after five minutes.
- Added offline original-web-asset reference inventory with hashes; references do not certify B08 commands.
- Python CI blocks non-loopback connections, keeping accidental router access out of unit tests.
- Added reproducible DOM interaction tests to CI. Existing live writes and security gates are unchanged.

## 0.5.8

- New default read-only router overview with grouped LAN navigation and Wi-Fi drafts based on actual returned fields.
- Dedicated snapshot GET endpoint; drafts never create server plans or executable Goform requests, even when legacy write mode is unlocked.
- Missing values remain unknown; firmware mismatch and failed refresh block draft preparation. No assumed radio/client association.
- DEV simulator remains at `demo`; existing controls remain at `live`.
- B08 original web-code verification and write/readback testing remain outstanding. No new Wi-Fi writes are enabled.

## 0.5.7

- New default DEV studio with grouped navigation and local-only Wi-Fi, device, reservation, LAN and DNS editors.
- Review changes before applying; simulate rejection, timeout, empty lists and reconnection.
- Live router panel preserved at `live`. Studio forbids network connections with CSP and resets on refresh.
- Demo controls do not establish A1 B08 write support.

## 0.5.6

- Tipka za uključivanje/isključivanje write moda (do restarta App-a), bez kontakta s routerom. Isključivanje blokira i DHCP rezervacije te poništava pripremljene radnje; pojedinačne potvrde i dodatne zaštite ostaju.

- Uklonjeni debug JSON/transport ispisi iz rezervacija; čisti nazivi stupaca i poruke o stanju.
- Grupirani izbornici: Pregled, Internet (4G/SIM/APN, Promet), Lokalna mreža (LAN/DHCP, DNS/AdGuard, Wi-Fi, Klijenti, NAT/Firewall), Sustav (Uređaj, API dijagnostika/Audit). Sve prethodne funkcije ostaju dostupne.
- Wi-Fi: pretraga, SSID-index filtar, sortiranje po imenu/IP-u/prijavljenom numeričkom RSSI-ju, izvoz filtriranih klijenata u JSON.
- Vrijeme očitanja, usporedba dostupnih radio polja između dva očitanja u istoj sesiji i matrica vraćenih/nepotvrđenih polja. Nema pretpostavke o SSID indeksu, RSSI jedinici ili podršci za write.
- Pogreška očitanja uklanja stari prikaz; blokirani paralelni Wi-Fi zahtjevi. Upute o write modu ostaju u podizborniku Sustav.
- Nema novih router naredbi, pozadinskog Wi-Fi pollinga ni promjena DHCP/DNS-a. Izvoz sadrži imena/IP/MAC i ostaje lokalno u pregledniku.

## 0.5.5 - Wi-Fi radio diagnostics (read-only)

- Add a Wi-Fi-tab-only read-only radio probe for band steering, DFS, automatic channel selection, channel and channel width candidates, and guest client counts. Unknown B08 fields are explicitly marked as not returned, not invented as supported.
- Add a connected Wi-Fi client snapshot grouped by ZTE-reported SSID index, with optional RSSI and link-rate values only if present in the original `station_list` response; do not assume SSID index means 2.4 or 5 GHz.
- Preserve single-key `station_list` semantics and normal status polling latency. No new router writes; DHCP/DNS and existing write logic unchanged.

## 0.5.0
- Display recovered `current_static_addr_list` records in a read-only LAN/DHCP table, with untrusted-value warning.
- Keep reservation values off MQTT and service logs; no router writes added.

## 0.5.0
- Run Python under S6 `with-contenv` to expose HAOS Supervisor token for read-only MQTT service discovery.
- Add non-secret MQTT transport error reason codes and token-path tests. No ZTE write changes.

## 0.5.0
- Startup self-test uses only two read requests instead of the 20+ field inventory, avoiding long timeouts.
- No router configuration changes.

## 0.4.7
- One read-only DHCP inventory self-test at app startup, enabled by default via `startup_probe_once`.
- Can be disabled in HAOS app options. Existing secrets/config remain untouched during update.
- No router write changes.

# Changelog

## 0.4.6
- Show recovered DHCP reservation probe result in UI (previously invisible).
- Optional one-shot MQTT diagnostics sensor, using MQTT service permission only (no Home Assistant admin API).
- Classify recovered list/dict/string structural metadata without publishing raw IP/MAC records.
- No additional router writes. All writes remain locked by default.

# Changelog

## 0.4.5
- Read-only recovery of malformed DHCP reservation API response with untrusted values excluded from write operations.
- Kept experimental router writes disabled by default.

## 0.4.4
- Read-only JSON encoding and syntax diagnostics for `current_static_addr_list`.

## 0.4.3
- Read-only compressed/content-type response diagnostics.

## 0.4.2
- GET/POST read-path diagnostics for DHCP reservation field.

## 0.4.1
- DHCP reservation inventory: distinguish empty values from failed queries.

## 0.4.0
- Expanded router management UI with gated experimental write operations.

## 0.5.1 - One-time MAC-IP static reservation test
- Added dedicated MQTT-discovered diagnostic button for a single controlled test of A1 B08 DHCP reservation write commands.
- Uses original ZTE WebUI fields for DHCP_RESERVATION_ADD/DEL and fixed dummy locally administered MAC plus 192.168.1.254 (outside known DHCP pool).
- Checks firmware, subnet, DHCP lease range, existing entries, then attempts to verify add and remove only the exact test entry.
- One-time marker prevents re-execution after reboot. No WAN/DHCP/Wi-Fi setting changes. Test button explicitly triggers a configuration write even with general writes disabled.

## 0.5.2 - Verified DHCP reservation management
- Add/Delete reservation editor in LAN / DHCP, backed by B08-tested `DHCP_RESERVATION_ADD` / `DHCP_RESERVATION_DEL`.
- Two-phase prepare + typed confirmation, 90-second expiry, fresh MAC/IP-list fingerprint and firmware checks, max 10 entries, duplicate checks, IPv4/subnet validation.
- Best-effort check for online clients using the requested IP with another MAC. Verified re-read after every write; no automatic retries or router reboots.
- Independent scope: general `write_enabled` remains false, but reservation Add/Delete is enabled after successful A1 B08 functional test. No DNS Option 6 write until separately verified.

## 0.5.3 - Read-only DHCP DNS Option 6 exploration

- Independently test likely LAN/DHCP DNS Goform field names against the actual B08 router.
- Read and scan a fixed list of stock WebUI JS/HTML paths for DHCP DNS handling.
- Publish sanitized metadata to `ZTE DHCP DNS Option 6 probe` in Home Assistant over MQTT.
- Never submit DNS or DHCP configuration writes; `option6_verified` remains false.

## 0.8.1

- Consolidate the four stock B08 main/guest 2.4/5 GHz access points into a mobile-friendly Wi-Fi Control Center; retain existing raw-status diagnostics under a collapsible advanced section.
- Add an explicit two-step GET-only refresh for sanitized original radio and access-point fields. No automatic extra reads, and unknown codes remain unknown.
- Add AP switch, SSID broadcast, client isolation and max-client local **before → after** drafts using strict original source values. Drafts never generate a Goform command or allow submission; freshness and firmware mismatch fail closed.
- Retain the original individual radio/AP read buttons and read-only compatibility report. No changes to router settings, DHCP/DNS or write gates.

## 0.8.2

- Organize the read-only preview into mobile-network, local-network and support sections, with dedicated 4G/SIM/APN, traffic, LAN/DHCP, DNS and system cards and quick navigation from the overview.
- Include `traffic` and `system_extra` in the bounded, allowlisted preview GET snapshot. Preserve unknown values as unread rather than zero or guessed units; leave raw B08 throughput/uptime codes uninterpreted.
- Exclude NAT/DMZ/UPnP/port-forwarding controls from the modern preview, because the target 4G connection uses CGNAT. Leave the legacy live panel and all write guards unchanged.
- Keep advanced system source inspection and sanitized diagnostics accessible under an expandable section; no router or HA Core configuration changes.

