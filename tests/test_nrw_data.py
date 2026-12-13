import copy
import csv
import unittest
from tools.import_nrw import ROOT,load,validate

class NRWDataTests(unittest.TestCase):
    def test_preserved_source(self):
        with (ROOT/'data/nrw-museums/source.csv').open(encoding='utf-8-sig',newline='') as f:
            rows=list(csv.DictReader(f))
        data=load()
        self.assertEqual(len(data),132)
        for r,raw in zip(data,rows):
            self.assertEqual(r['raw_source'],{k:v or None for k,v in raw.items()})
            self.assertEqual(len(r['raw_source']),16)
        for key,count in [('address',3),('website_url',2),('wikipedia_url',16)]:
            self.assertEqual(sum(not r[key] for r in data),count)

    def test_reject_corrupt_data(self):
        for changes in [{'latitude':100,'longitude':7},{'name':None},{'website_url':'javascript:alert(1)'},{'coordinate_status':'verified','coordinate_source':None}]:
            data=copy.deepcopy(load())
            data[0].update(changes)
            with self.assertRaises(ValueError):validate(data)
        data=load()
        with self.assertRaises(ValueError):validate(data+[data[0]])

if __name__=='__main__':unittest.main()
