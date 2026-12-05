import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'zte_manager/src'))
import reservation_capacity_test as cap

class Fake:
 def __init__(self, limit=11, fail_read=False):
  self.rows=[{'mac':f'02:00:00:00:00:{i:02X}','ip':f'192.168.1.{i+10}'} for i in range(9)]
  self.original=[dict(r) for r in self.rows];self.limit=limit;self.calls=[];self.fail_read=fail_read
 def query_groups(self, keys):return {},{}
 def clients(self,strict=False):return [],None
 def lan_clients(self,strict=False):return []
 def _ad(self):return 'fake'
 def _request(self,path,params):
  self.calls.append(params)
  if params['goformId'].endswith('ADD'):
   if len(self.rows)>=self.limit:return {'result':'failure'}
   self.rows.append({'mac':params['mac_addr'],'ip':params['ip_addr']})
  else:self.rows=[r for r in self.rows if r['mac']!=params['mac_addr'].strip(';')]
  return {'result':'success'}
 def read(self):
  if self.fail_read and len(self.rows)==10:raise ValueError('read fails')
  return self.rows

class CapacityTests(unittest.TestCase):
 def run_fake(self,f):
  with patch.object(cap,'validate_router',return_value=('192.168.1.1','192.168.1.0/24')),patch.object(cap,'validated_rows',side_effect=lambda c:c.read()):return cap.run(f)
 def test_eleven_and_cleanup(self):
  f=Fake();r=self.run_fake(f);self.assertTrue(r['eleven_observed']);self.assertTrue(r['original_pairs_restored']);self.assertEqual(f.rows,f.original);self.assertEqual(len(f.calls),4)
 def test_rejected_eleven_still_cleanup(self):
  f=Fake(10);r=self.run_fake(f);self.assertFalse(r['eleven_observed']);self.assertEqual(r['attempts'][1]['readback_count'],10);self.assertEqual(f.rows,f.original)
 def test_failed_read_cleanup(self):
  f=Fake(fail_read=True);r=self.run_fake(f);self.assertTrue(r['original_pairs_restored']);self.assertEqual(len(f.calls),2)
 def test_preexisting_identity_no_write(self):
  f=Fake();f.rows[0]['mac']=cap.TARGETS[0][0]
  with self.assertRaises(ValueError):self.run_fake(f)
  self.assertEqual(f.calls,[])
 def test_client_collision_no_write(self):
  f=Fake();f.lan_clients=lambda strict:[{'ip_addr':'192.168.1.254'}]
  with self.assertRaises(ValueError):self.run_fake(f)
  self.assertEqual(f.calls,[])
