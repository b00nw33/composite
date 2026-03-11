#!/usr/bin/env python3
"""
Simple test script to verify FastAPI application works correctly
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # Test importing the FastAPI app
    import app
    print("✓ FastAPI app imported successfully")
    
    # Test that the app object exists
    if hasattr(app, 'app'):
        print("✓ FastAPI app object exists")
        print(f"✓ App title: {app.app.title}")
        print(f"✓ App description: {app.app.description}")
    else:
        print("✗ FastAPI app object not found")
        sys.exit(1)
    
    # Test that all required functions exist
    required_functions = [
        'get_factor_pairs',
        'is_prime', 
        'get_prime_factorization',
        'get_factors',
        'get_primes_in_range',
        'gcd_multiple',
        'lcm_multiple'
    ]
    
    for func_name in required_functions:
        if hasattr(app, func_name):
            print(f"✓ Function {func_name} exists")
        else:
            print(f"✗ Function {func_name} not found")
            sys.exit(1)
    
    # Test some basic functionality
    print("\n--- Testing basic functionality ---")
    
    # Test is_prime function
    test_cases = [
        (2, True),
        (3, True), 
        (4, False),
        (17, True),
        (25, False)
    ]
    
    for num, expected in test_cases:
        result = app.is_prime(num)
        if result == expected:
            print(f"✓ is_prime({num}) = {result}")
        else:
            print(f"✗ is_prime({num}) = {result}, expected {expected}")
            sys.exit(1)
    
    # Test get_factor_pairs function
    test_pairs = app.get_factor_pairs(12)
    expected_pairs = [[1, 12], [2, 6], [3, 4]]
    if test_pairs == expected_pairs:
        print(f"✓ get_factor_pairs(12) = {test_pairs}")
    else:
        print(f"✗ get_factor_pairs(12) = {test_pairs}, expected {expected_pairs}")
        sys.exit(1)
    
    print("\n🎉 All tests passed! FastAPI application is ready.")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
    print("Make sure FastAPI and its dependencies are installed:")
    print("pip install fastapi uvicorn[standard] python-multipart")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)