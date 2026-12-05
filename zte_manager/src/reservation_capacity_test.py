"""Explicit, fixed-scope 9→10→11 capacity probe with cleanup; never reboot."""
from static_reservations import validated_rows, validate_router, fingerprint

TARGETS = (
    ('02:5A:54:45:00:FD', '192.168.1.253', 'ZTE-CAP-10'),
    ('02:5A:54:45:00:FE', '192.168.1.254', 'ZTE-CAP-11'),
)
CONFIRM = 'TEST_11_I_OCISTI'


def run(client):
    groups, errors = client.query_groups(['device', 'lan', 'dhcp'])
    gw, network = validate_router(groups)
    if errors or str(gw) != '192.168.1.1' or str(network) != '192.168.1.0/24':
        raise ValueError('Unexpected router/network')
    before = validated_rows(client)
    if len(before) != 9:
        raise ValueError('Capacity test requires exactly 9 existing reservations')
    macs = {t[0] for t in TARGETS}; ips = {t[1] for t in TARGETS}
    if any(r['mac'] in macs or r['ip'] in ips for r in before):
        raise ValueError('Test identity/address already reserved; abort')
    # Strict client reads: failure is not an empty network.
    wifi, _ = client.clients(strict=True)
    lan = client.lan_clients(strict=True)
    if any(str(r.get('ip_addr')) in ips or str(r.get('mac_addr','')).upper() in macs for r in wifi + lan):
        raise ValueError('Test identity/address observed in client lists; abort')
    initial = fingerprint(before)
    attempts, cleanup, attempted = [], [], []
    failure = None
    try:
        for index, (mac, ip, name) in enumerate(TARGETS):
            current = validated_rows(client)
            if fingerprint([r for r in current if r['mac'] not in macs]) != initial or len(current) != 9 + index:
                raise ValueError('Reservation set changed before next step')
            attempted.append((mac, ip))  # includes uncertain sends, to clean up
            accepted = False
            try:
                reply = client._request('/goform/goform_set_cmd_process',
                    {'isTest':'false','goformId':'DHCP_RESERVATION_ADD','AD':client._ad(),
                     'host_name':name,'mac_addr':mac,'ip_addr':ip,'domain':''})
                accepted = str(reply.get('result','')).lower() in ('0','success')
            except Exception:
                pass  # readback, not a retry, determines the outcome
            after = validated_rows(client)
            unchanged = fingerprint([r for r in after if r['mac'] not in macs]) == initial
            present = any(r['mac'] == mac and r['ip'] == ip for r in after)
            attempts.append({'target_count':10+index,'accepted':accepted,'readback_count':len(after),
                             'target_present':present,'original_pairs_unchanged':unchanged})
            if not present or not unchanged or len(after) != 10 + index:
                break
    except Exception as exc:
        failure = type(exc).__name__
    finally:
        # Only the two identities proven absent before testing can be deleted.
        for mac, ip in reversed(attempted):
            accepted = False
            try:
                reply = client._request('/goform/goform_set_cmd_process',
                    {'isTest':'false','goformId':'DHCP_RESERVATION_DEL','AD':client._ad(),'mac_addr':mac+';'})
                accepted = str(reply.get('result','')).lower() in ('0','success')
            except Exception:
                pass
            cleanup.append({'mac':mac,'accepted':accepted})
    try:
        final = validated_rows(client)
        restored = fingerprint(final) == initial
        final_count = len(final)
    except Exception:
        restored = False; final_count = None
    eleven = any(a['target_count']==11 and a['target_present'] and a['readback_count']==11
                 and a['original_pairs_unchanged'] for a in attempts)
    return {'status':'complete' if restored else 'cleanup_unverified','eleven_observed':eleven,
            'before_count':9,'after_count':final_count,'original_pairs_restored':restored,
            'attempts':attempts,'cleanup':cleanup,'error_type':failure,
            'note':'Live readback only; persistence after reboot and DHCP assignment are not tested.'}
