import unittest
from eval_leakage_graph import run
class DomainTests(unittest.TestCase):
 def test_equal_hash_crosses_split(self):
  r=run({'records':[{'id':'a','split':'train','content_sha256':'a'*64},{'id':'b','split':'test','content_sha256':'a'*64}]});self.assertEqual(r['leaking_component_count'],1);self.assertEqual(r['components'][0]['witnesses'][0]['path'][0]['kind'],'equal_declared_hash')
 def test_unconfirmed_link_does_not_merge(self):
  r=run({'records':[{'id':'a','split':'train'},{'id':'b','split':'test'}],'links':[{'id':'x','from':'a','to':'b','confirmed':False}]});self.assertEqual(r['leaking_component_count'],0);self.assertEqual(r['ignored_unconfirmed_links'],['x'])
 def test_transitive_lineage_witness(self):
  r=run({'records':[{'id':'a','split':'train'},{'id':'b','split':'validation'},{'id':'c','split':'test'}],'links':[{'id':str(i),'from':a,'to':b,'confirmed':True} for i,(a,b) in enumerate([('a','b'),('b','c')])]});self.assertEqual(len(r['components'][0]['witnesses'][0]['path']),2)
 def test_same_split_duplicate_not_cross_split_leak(self):self.assertEqual(run({'records':[{'id':id,'split':'train','content_sha256':'a'*64} for id in 'ab']})['leaking_component_count'],0)
 def test_unknown_link_rejected(self):
  with self.assertRaises(ValueError):run({'records':[{'id':'a','split':'train'}],'links':[{'id':'x','from':'a','to':'b','confirmed':True}]})
