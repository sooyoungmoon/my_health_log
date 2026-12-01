import unittest
import tempfile
from pathlib import Path
from datetime import date,timedelta
import sqlite3
import database as db
from seed_data import seed

class HealthTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)/'test.db'
        db.init_db(self.path)
        self.values = (date.today().isoformat(),7500,7.5,1500,30)
    def add(self):
        return db.create_record(*self.values,path=self.path)
    def test_create_read(self):
        self.add()
        self.assertEqual(db.list_records(self.path)[0]['steps'],7500)
    def test_duplicate(self):
        self.add()
        with self.assertRaises(sqlite3.IntegrityError): self.add()
    def test_update(self):
        rid=self.add()
        self.assertTrue(db.update_record(rid,self.values[0],8000,8.0,2000,45,path=self.path))
        self.assertEqual(db.list_records(self.path)[0]['steps'],8000)
    def test_delete(self):
        rid=self.add()
        self.assertTrue(db.delete_record(rid,self.path))
        self.assertEqual(db.list_records(self.path),[])
    def test_invalid(self):
        for index,value in [(0,'bad'),(0,(date.today()+timedelta(days=1)).isoformat()),(1,-1),(1,1.5),(1,100001),(2,25),(2,float('nan')),(3,-1),(4,1441)]:
            with self.subTest(index=index,value=value):
                args=list(self.values); args[index]=value
                with self.assertRaises(ValueError): db.create_record(*args,path=self.path)
        self.assertEqual(db.list_records(self.path),[])
    def test_invalid_update(self):
        rid=self.add()
        with self.assertRaises(ValueError): db.update_record(rid,self.values[0],-1,7.5,1500,30,path=self.path)
        self.assertEqual(db.list_records(self.path)[0]['steps'],7500)
    def test_seed(self):
        self.assertEqual(seed(self.path),14)
        self.assertEqual(seed(self.path),0)
        self.assertEqual(len(db.list_records(self.path)),14)
    def test_missing(self):
        self.assertFalse(db.delete_record(999,self.path))
        self.assertFalse(db.update_record(999,*self.values,path=self.path))
