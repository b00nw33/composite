from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from math import gcd
from functools import reduce

app = FastAPI(title="Composite Numbers Math API", description="Interactive frontend for mathematical operations")
templates = Jinja2Templates(directory="templates")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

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

@app.get("/api/number/{value}", response_model=dict)
async def number_info(value: int):
    """Get information about a single number."""
    abs_value = abs(value)
    
    return {
        'success': True,
        'result': {
            'number': value,
            'isPrime': is_prime(abs_value),
            'factorPairs': get_factor_pairs(abs_value),
            'primeFactorization': get_prime_factorization(abs_value),
        }
    }

@app.get("/api/numbers", response_model=dict)
async def numbers_batch(numbers: str = Query(..., description="Comma-separated numbers, e.g., 12,15,18")):
    """Get information about multiple numbers."""
    if not numbers:
        raise HTTPException(status_code=400, detail="Please provide numbers parameter, e.g., ?numbers=12,15,18")
    
    try:
        number_array = [int(n.strip()) for n in numbers.split(',')]
    except ValueError:
        raise HTTPException(status_code=400, detail="Please provide valid integers.")
    
    results = []
    for value in number_array:
        abs_value = abs(value)
        results.append({
            'number': value,
            'isPrime': is_prime(abs_value),
            'factorPairs': get_factor_pairs(abs_value),
            'primeFactorization': get_prime_factorization(abs_value),
        })
    
    return {
        'success': True,
        'result': {
            'numbers': results
        }
    }

@app.get("/api/primes", response_model=dict)
async def prime_range(start: int = Query(1, description="Start of range"), end: int = Query(100, description="End of range")):
    """Get prime numbers in a range."""
    primes = get_primes_in_range(start, end)
    
    return {
        'success': True,
        'result': {
            'range': {'start': start, 'end': end},
            'primes': primes,
            'count': len(primes)
        }
    }

@app.get("/api/factors", response_model=dict)
async def factors(number: int = Query(..., description="Number to find factors for")):
    """Get all factors of a number."""
    if not number:
        raise HTTPException(status_code=400, detail="Please provide a number parameter.")
    
    abs_value = abs(number)
    factors_list = get_factors(abs_value)
    
    return {
        'success': True,
        'result': {
            'number': number,
            'factors': factors_list,
            'count': len(factors_list)
        }
    }

@app.get("/api/gcd", response_model=dict)
async def gcd_endpoint(numbers: str = Query(..., description="Comma-separated numbers, e.g., 12,15,18")):
    """Calculate GCD of multiple numbers."""
    if not numbers:
        raise HTTPException(status_code=400, detail="Please provide numbers parameter, e.g., ?numbers=12,15,18")
    
    try:
        number_array = [int(n.strip()) for n in numbers.split(',')]
    except ValueError:
        raise HTTPException(status_code=400, detail="Please provide valid integers.")
    
    if len(number_array) < 2:
        raise HTTPException(status_code=400, detail="Please provide at least 2 numbers.")
    
    result = gcd_multiple(*number_array)
    
    return {
        'success': True,
        'result': {
            'numbers': number_array,
            'gcd': result
        }
    }

@app.get("/api/lcm", response_model=dict)
async def lcm_endpoint(numbers: str = Query(..., description="Comma-separated numbers, e.g., 12,15,18")):
    """Calculate LCM of multiple numbers."""
    if not numbers:
        raise HTTPException(status_code=400, detail="Please provide numbers parameter, e.g., ?numbers=12,15,18")
    
    try:
        number_array = [int(n.strip()) for n in numbers.split(',')]
    except ValueError:
        raise HTTPException(status_code=400, detail="Please provide valid integers.")
    
    if len(number_array) < 2:
        raise HTTPException(status_code=400, detail="Please provide at least 2 numbers.")
    
    result = lcm_multiple(*number_array)
    
    return {
        'success': True,
        'result': {
            'numbers': number_array,
            'lcm': result
        }
    }

@app.get("/", response_model=dict)
async def health_check():
    """Health check endpoint."""
    return {
        'success': True,
        'message': 'Composite Numbers Math API is running',
        'endpoints': {
            'GET /api/number/{value}': 'Get information about a single number',
            'GET /api/numbers?numbers=12,15,18': 'Get information about multiple numbers',
            'GET /api/primes?start=1&end=100': 'Get prime numbers in a range',
            'GET /api/factors?number=12': 'Get all factors of a number',
            'GET /api/gcd?numbers=12,15,18': 'Calculate GCD of multiple numbers',
            'GET /api/lcm?numbers=12,15,18': 'Calculate LCM of multiple numbers'
        }
    }

@app.get("/frontend", response_class=HTMLResponse)
async def frontend(request: Request):
    """Serve the frontend interface."""
    return templates.TemplateResponse("index.html", {"request": request})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080, reload=True)
