import unittest
from engine import plan
class TestPlan(unittest.TestCase):
    def test_shortage(self):
        r=dict(stock=120,daily_usage=60,lead_days=2,safety_stock=80,incoming=0,pack_size=20)
        self.assertEqual(plan([r])[0]['reorder_qty'],500)
    def test_incoming(self):
        r=dict(stock=120,daily_usage=60,lead_days=2,safety_stock=80,incoming=100,pack_size=20)
        self.assertEqual(plan([r])[0]['reorder_qty'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): plan([dict(stock=-1,daily_usage=1,lead_days=1,safety_stock=1,pack_size=1)])
