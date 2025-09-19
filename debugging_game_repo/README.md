# Gamified Debugging Repository

A collection of code examples designed for debugging practice across different domains and difficulty levels. Each challenge is organized in its own directory with code files and comprehensive test suites.

## Repository Structure

### ML Directory (`ml/`)
Machine learning implementations with varying complexity:

- **`beginner_linear_regression/`** (BUGGY) - Simple linear regression with basic bugs
  - `beginner_linear_regression.py` - Implementation file
  - `tests.json` - Test cases and expected outputs
- **`intermediate_knn_classifier/`** (CLEAN) - K-nearest neighbors implementation
  - `intermediate_knn_classifier.py` - Implementation file
  - `tests.json` - Test cases and validation criteria
- **`advanced_neural_network/`** (BUGGY) - Basic neural network with subtle logic errors
  - `advanced_neural_network.py` - Implementation file
  - `tests.json` - Test cases and convergence criteria

### Competitive Programming Directory (`competitive_programming/`)
Algorithm implementations for practice:

- **`beginner_two_sum/`** (CLEAN) - Two sum problem solution
  - `beginner_two_sum.py` - Implementation file
  - `tests.json` - Test cases with various inputs
- **`intermediate_binary_search/`** (BUGGY) - Binary search with off-by-one errors
  - `intermediate_binary_search.py` - Implementation file
  - `tests.json` - Test cases and bug descriptions
- **`advanced_graph_dfs/`** (BUGGY) - Graph DFS traversal with logic issues
  - `advanced_graph_dfs.py` - Implementation file
  - `tests.json` - Graph test cases and expected traversals

### Flask APIs Directory (`flask_apis/`)
Web API implementations with security and validation focus:

- **`beginner_hello_api/`** (CLEAN) - Simple GET/POST endpoints
  - `beginner_hello_api.py` - Implementation file
  - `tests.json` - HTTP request/response test cases
- **`intermediate_user_crud/`** (BUGGY) - User CRUD operations with validation bugs
  - `intermediate_user_crud.py` - Implementation file
  - `tests.json` - API endpoint tests and validation requirements
- **`advanced_auth_api/`** (BUGGY) - JWT authentication API with security flaws
  - `advanced_auth_api.py` - Implementation file
  - `tests.json` - Authentication tests and security considerations

## File Conventions

Each file includes:
- `# DIFFICULTY: BEGINNER/INTERMEDIATE/ADVANCED` - Complexity level
- `# STATUS: CLEAN/BUGGY` - Whether the code contains intentional bugs
- 10-20 lines of functional code
- Clear comments explaining the purpose

## Bug Types Included

- **Simple bugs**: Wrong operators, missing return statements
- **Logic bugs**: Off-by-one errors, incorrect conditionals
- **Type errors**: String/int mismatches, None handling
- **Security flaws**: Authentication issues, validation gaps

## Test Files Structure

Each challenge directory contains a `tests.json` file with:
- **Test cases**: Input/output pairs for validation
- **Expected behavior**: Description of correct functionality
- **Bug descriptions**: Hints about issues to fix (for BUGGY files)
- **Security considerations**: Authentication and validation requirements (for API files)
- **Validation criteria**: Success metrics for complex algorithms

## Usage

1. **Navigate to a challenge directory** (e.g., `ml/beginner_linear_regression/`)
2. **Read the `tests.json` file** to understand requirements and test cases
3. **Run the Python file** to see current behavior
4. **For BUGGY files**: Debug and fix issues until all tests pass
5. **For CLEAN files**: Study the correct implementation and understand the pattern

### Running Tests

Each `tests.json` file provides the expected inputs and outputs. You can create your own test runner or manually verify the results against the specifications provided.

### Example Test Structure
```json
{
  "test_name": "Example Tests",
  "difficulty": "BEGINNER",
  "status": "BUGGY",
  "test_cases": [
    {
      "description": "Test description",
      "input": {...},
      "expected_output": {...}
    }
  ],
  "bugs_to_fix": ["Bug description 1", "Bug description 2"]
}
```