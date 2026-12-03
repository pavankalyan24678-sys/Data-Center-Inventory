import unittest
from validate import validate
class InventoryTests(unittest.TestCase):
 def test_collision(self):
  inv={"rack_units":42,"devices":[{"id":"a","serial":"1","start_u":5,"height_u":2},{"id":"b","serial":"2","start_u":6,"height_u":1}]}
  self.assertTrue(any("collision" in s for s in validate(inv)))
if __name__=="__main__": unittest.main()
