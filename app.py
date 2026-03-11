from flask import Flask, request, jsonify, render_template
from math import gcd
from functools import reduce

app = Flask(__name__)

def get_factor_pairs(n):
    """Get all factor pairs of a number."""
    pairs = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            pairs.append([i, n // i])
    return pairs

def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def get_prime_factorization(n):
    """Get prime factorization of a number."""
    factors = {}
    num = abs(n)
    
    if num < 2:
        return factors
    
    # Factor out 2s
    while num % 2 == 0:
        factors["2"] = factors.get("2", 0) + 1
        num //= 2
    
    # Factor odd numbers
    for i in range(3, int(num**0.5) + 1, 2):
        while num % i == 0:
            factors[str(i)] = factors.get(str(i), 0) + 1
            num //= i
    
    # If remainder is prime
    if num > 1:
        factors[str(num)] = factors.get(str(num), 0) + 1
    
    return factors

def get_factors(n):
    """Get all factors of a number."""
    factors = []
    abs_value = abs(n)
    
    for i in range(1, int(abs_value**0.5) + 1):
        if abs_value % i == 0:
            factors.append(i)
            if i != abs_value // i:
                factors.append(abs_value // i)
    
    return sorted(factors)

def get_primes_in_range(start, end):
    """Get all prime numbers in a range."""
    primes = []
    min_val = max(2, int(start))
    max_val = int(end)
    
    for num in range(min_val, max_val + 1):
        if is_prime(num):
            primes.append(num)
    
    return primes

def gcd_multiple(*numbers):
    """Calculate GCD of multiple numbers."""
    if not numbers:
        return 0
    if len(numbers) == 1:
        return abs(numbers[0])
    
    result = abs(numbers[0])
    for num in numbers[1:]:
        result = gcd(result, abs(num))
        if result == 1:
            break
    
    return result

def lcm_multiple(*numbers):
    """Calculate LCM of multiple numbers."""
    if not numbers:
        return 0
    if len(numbers) == 1:
        return abs(numbers[0])
    
    def lcm(a, b):
        return abs(a * b) // gcd(a, b)
    
    result = abs(numbers[0])
    for num in numbers[1:]:
        result = lcm(result, abs(num))
        if result == 0:
            break
    
    return result

@app.route('/api/number/<int:value>', methods=['GET'])
def number_info(value):
    """Get information about a single number."""
    abs_value = abs(value)
    
    return jsonify({
        'success': True,
        'result': {
            'number': value,
            'isPrime': is_prime(abs_value),
            'factorPairs': get_factor_pairs(abs_value),
            'primeFactorization': get_prime_factorization(abs_value),
        }
    })

@app.route('/api/numbers', methods=['GET'])
def numbers_batch():
    """Get information about multiple numbers."""
    numbers_param = request.args.get('numbers')
    
    if not numbers_param:
        return jsonify({
            'success': False,
            'error': 'Please provide numbers parameter, e.g., ?numbers=12,15,18'
        }), 400
    
    try:
        number_array = [int(n.strip()) for n in numbers_param.split(',')]
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Please provide valid integers.'
        }), 400
    
    results = []
    for value in number_array:
        abs_value = abs(value)
        results.append({
            'number': value,
            'isPrime': is_prime(abs_value),
            'factorPairs': get_factor_pairs(abs_value),
            'primeFactorization': get_prime_factorization(abs_value),
        })
    
    return jsonify({
        'success': True,
        'result': {
            'numbers': results
        }
    })

@app.route('/api/primes', methods=['GET'])
def prime_range():
    """Get prime numbers in a range."""
    start = request.args.get('start', '1')
    end = request.args.get('end', '100')
    
    try:
        start_val = int(start)
        end_val = int(end)
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Please provide valid start and end parameters.'
        }), 400
    
    primes = get_primes_in_range(start_val, end_val)
    
    return jsonify({
        'success': True,
        'result': {
            'range': {'start': start_val, 'end': end_val},
            'primes': primes,
            'count': len(primes)
        }
    })

@app.route('/api/factors', methods=['GET'])
def factors():
    """Get all factors of a number."""
    number = request.args.get('number')
    
    if not number:
        return jsonify({
            'success': False,
            'error': 'Please provide a number parameter.'
        }), 400
    
    try:
        num = int(number)
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Please provide a valid integer.'
        }), 400
    
    abs_value = abs(num)
    factors_list = get_factors(abs_value)
    
    return jsonify({
        'success': True,
        'result': {
            'number': num,
            'factors': factors_list,
            'count': len(factors_list)
        }
    })

@app.route('/api/gcd', methods=['GET'])
def gcd_endpoint():
    """Calculate GCD of multiple numbers."""
    numbers_param = request.args.get('numbers')
    
    if not numbers_param:
        return jsonify({
            'success': False,
            'error': 'Please provide numbers parameter, e.g., ?numbers=12,15,18'
        }), 400
    
    try:
        number_array = [int(n.strip()) for n in numbers_param.split(',')]
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Please provide valid integers.'
        }), 400
    
    if len(number_array) < 2:
        return jsonify({
            'success': False,
            'error': 'Please provide at least 2 numbers.'
        }), 400
    
    result = gcd_multiple(*number_array)
    
    return jsonify({
        'success': True,
        'result': {
            'numbers': number_array,
            'gcd': result
        }
    })

@app.route('/api/lcm', methods=['GET'])
def lcm_endpoint():
    """Calculate LCM of multiple numbers."""
    numbers_param = request.args.get('numbers')
    
    if not numbers_param:
        return jsonify({
            'success': False,
            'error': 'Please provide numbers parameter, e.g., ?numbers=12,15,18'
        }), 400
    
    try:
        number_array = [int(n.strip()) for n in numbers_param.split(',')]
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Please provide valid integers.'
        }), 400
    
    if len(number_array) < 2:
        return jsonify({
            'success': False,
            'error': 'Please provide at least 2 numbers.'
        }), 400
    
    result = lcm_multiple(*number_array)
    
    return jsonify({
        'success': True,
        'result': {
            'numbers': number_array,
            'lcm': result
        }
    })

@app.route('/', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'success': True,
        'message': 'Composite Numbers Math API is running',
        'endpoints': {
            'GET /api/number/<value>': 'Get information about a single number',
            'GET /api/numbers?numbers=12,15,18': 'Get information about multiple numbers',
            'GET /api/primes?start=1&end=100': 'Get prime numbers in a range',
            'GET /api/factors?number=12': 'Get all factors of a number',
            'GET /api/gcd?numbers=12,15,18': 'Calculate GCD of multiple numbers',
            'GET /api/lcm?numbers=12,15,18': 'Calculate LCM of multiple numbers'
        }
    })

@app.route('/frontend', methods=['GET'])
def frontend():
    """Serve the frontend interface."""
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)