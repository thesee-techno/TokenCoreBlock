# test_tokencoreblock.py
"""
Tests for TokenCoreBlock module.
"""

import unittest
from tokencoreblock import TokenCoreBlock

class TestTokenCoreBlock(unittest.TestCase):
    """Test cases for TokenCoreBlock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenCoreBlock()
        self.assertIsInstance(instance, TokenCoreBlock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenCoreBlock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
