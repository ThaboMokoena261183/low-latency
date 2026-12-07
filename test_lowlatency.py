# test_lowlatency.py
"""
Tests for low-latency module.
"""

import unittest
from lowlatency import low-latency

class Testlow-latency(unittest.TestCase):
    """Test cases for low-latency class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = low-latency()
        self.assertIsInstance(instance, low-latency)
        
    def test_run_method(self):
        """Test the run method."""
        instance = low-latency()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
