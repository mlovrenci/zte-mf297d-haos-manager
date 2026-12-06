# A1 B08 reservation capacity observation

On 2026-12-05, following explicit user authorization, Manager 0.8.3 performed a fixed live 9 → 10 → 11 → 9 test on MF297D firmware CR_A1HRMF297DV1.0.0B08.

- Both ADD requests returned success.
- Independent reservation reads returned 10 and then 11 records, including the respective test identity.
- The original nine MAC/IP pairs were unchanged after each ADD.
- Both temporary identities were deleted. A separate post-test read confirmed exactly the original nine pairs and no test identities.
- DHCP remained enabled with its prior pool and lease duration; PPP was connected after testing. No router reboot, pool/DNS/Wi-Fi setting change was requested.
- Write mode was locked after completion.

Stock `/js/config/config.js` defines `staticMacIPAddress:10` (SHA-256 `5bcda613d55ad9d2da687ffe022712d5419856061dcdcd51c6b654f307d99154`). This live test disproves a hard ten-record ADD/readback limit for the tested device/session. It does NOT determine the actual maximum, establish 22-record support, prove DHCP assignment to an eleventh real client, or prove persistence across reboot. Since 0.8.4 the ordinary Manager no longer enforces the disproven ten-record limit. Every ADD/DEL verifies the entire expected MAC/IP set; a rejection or unrelated change is not reported as verified. The fixed capacity route remains limited to its exact test.
