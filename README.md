# Composite Numbers Math API

A FastAPI-based REST API for mathematical operations and number theory calculations.

## Features

- **Single Number Analysis**: Get prime status, factor pairs, and prime factorization
- **Batch Processing**: Analyze multiple numbers in a single request
- **Prime Range Queries**: Find all prime numbers within a specified range
- **Factor Analysis**: Get all factors of a number
- **GCD/LCM Calculations**: Calculate Greatest Common Divisor and Least Common Multiple for multiple numbers

## Quick Start

### Prerequisites

- Python 3.8+
- pip (Python package installer)

### Installation

1. Clone or download this project
2. Navigate to the project directory:
   ```bash
   cd composite
   ```
3. Install dependencies using uv:
   ```bash
   uv sync
   ```

### Running the Server

Start the development server:
```bash
uv run python app.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check
```http
GET /
```
Returns API status and available endpoints.

### Single Number Information
```http
GET /api/number/{value}
```
Get comprehensive information about a single number.

**Example**: `GET /api/number/12`

**Response**:
```json
{
  "success": true,
  "result": {
    "number": 12,
    "isPrime": false,
    "factorPairs": [[1, 12], [2, 6], [3, 4]],
    "primeFactorization": {"2": 2, "3": 1}
  }
}
```

### Batch Number Analysis
```http
GET /api/numbers?numbers=12,15,18
```
Analyze multiple numbers in one request.

**Response**:
```json
{
  "success": true,
  "result": {
    "numbers": [
      {
        "number": 12,
        "isPrime": false,
        "factorPairs": [[1, 12], [2, 6], [3, 4]],
        "primeFactorization": {"2": 2, "3": 1}
      },
      {
        "number": 15,
        "isPrime": false,
        "factorPairs": [[1, 15], [3, 5]],
        "primeFactorization": {"3": 1, "5": 1}
      }
    ]
  }
}
```

### Prime Numbers in Range
```http
GET /api/primes?start=1&end=100
```
Get all prime numbers within a specified range.

**Response**:
```json
{
  "success": true,
  "result": {
    "range": {"start": 1, "end": 100},
    "primes": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97],
    "count": 25
  }
}
```

### Factors of a Number
```http
GET /api/factors?number=24
```
Get all factors of a number.

**Response**:
```json
{
  "success": true,
  "result": {
    "number": 24,
    "factors": [1, 2, 3, 4, 6, 8, 12, 24],
    "count": 8
  }
}
```

### GCD Calculation
```http
GET /api/gcd?numbers=12,15,18
```
Calculate the Greatest Common Divisor of multiple numbers.

**Response**:
```json
{
  "success": true,
  "result": {
    "numbers": [12, 15, 18],
    "gcd": 3
  }
}
```

### LCM Calculation
```http
GET /api/lcm?numbers=12,15,18
```
Calculate the Least Common Multiple of multiple numbers.

**Response**:
```json
{
  "success": true,
  "result": {
    "numbers": [12, 15, 18],
    "lcm": 180
  }
}
```

## Testing

The project includes a comprehensive test file for REST clients:

- **File**: `test_endpoints.http`
- **Usage**: Open with VS Code and the REST Client extension
- **Contents**: All endpoints with example requests and error cases

### Running Tests

1. Install the REST Client extension in VS Code
2. Open `test_endpoints.http`
3. Click "Send Request" next to each endpoint

## Error Handling

The API provides consistent error responses:

```json
{
  "success": false,
  "error": "Error description"
}
```

Common error scenarios:
- Invalid number formats
- Missing required parameters
- Insufficient numbers for GCD/LCM calculations

## Development

### Adding New Endpoints

1. Add the route in `app.py` using FastAPI syntax
2. Implement the handler function with proper type hints
3. Add validation and error handling
4. Update this README

### Code Style

The project follows standard Python conventions:
- Use docstrings for all functions
- Include type hints where appropriate
- Follow PEP 8 guidelines

## Dependencies

- **FastAPI**: Web framework
- **Standard Library**: `math`, `functools` for mathematical operations

## License

This project is open source. See LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## Support

For issues and questions:
- Check the error responses from the API
- Review the test file for usage examples
- Ensure all required parameters are provided