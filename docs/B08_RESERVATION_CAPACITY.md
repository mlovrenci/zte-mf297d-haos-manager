# A1 B08 reservation capacity observation

On 2026-12-05, following explicit user authorization, Manager 0.8.3 performed a fixed live 9 → 10 → 11 → 9 test on MF297D firmware CR_A1HRMF297DV1.0.0B08.

- Both ADD requests returned success.
- Independent reservation reads returned 10 and then 11 records, including the respective test identity.
- The original nine MAC/IP pairs were unchanged after each ADD.
- Both temporary identities were deleted. A separate post-test read confirmed exactly the original nine pairs and no test identities.
- DHCP remained enabled with its prior pool and lease duration; PPP was connected after testing. No router reboot, pool/DNS/Wi-Fi setting change was requested.
- Write mode was locked after completion.

Stock `/js/config/config.js` defines `staticMacIPAddress:10` (SHA-256 `5bcda613d55ad9d2da687ffe022712d5419856061dcdcd51c6b654f307d99154`). This live test disproves a hard ten-record ADD/readback limit for the tested device/session. It does NOT determine the actual maximum, establish 22-record support, prove DHCP assignment to an eleventh real client, or prove persistence across reboot. Since 0.8.4 the ordinary Manager no longer enforces the disproven ten-record limit. Every ADD/DEL verifies the entire expected MAC/IP set; a rejection or unrelated change is not reported as verified. The fixed capacity route remains limited to its exact test.


## Authorized real-device rollout, 2026-12-06

Manager 0.8.4 added thirteen real-device bindings to the original nine, with exact complete MAC/IP readback verification after each operation (22 records verified). The next ADD returned success but its verification failed; subsequent router API calls failed with URLError. Further mutations were stopped immediately and write mode locked. No router reboot, DHCP pool, DNS or Wi-Fi write was sent. Home Assistant remained reachable and its host/supervisor internet connectivity checks passed.

The 23rd record and the current full table are **unverified**. This observation does not establish a maximum of 22, prove that capacity caused the API failure, or prove DHCP assignment/reboot persistence. Do not retry the last ADD or continue growing the table until complete readback and management-service health are restored and the failure is investigated. The user was away from the home LAN, so independent browser reachability was not confirmed.
