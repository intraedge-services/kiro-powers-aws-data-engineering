# Error Handling Framework

Composable error handling with categorized exceptions and configurable resilience.

## Components
- `base_error_handler.py` — Error categorization and base handling (all jobs)
- `retry_handler.py` — Exponential backoff retry (standard + critical jobs)
- `circuit_breaker.py` — Cascade failure prevention (critical jobs only)
- `dead_letter_handler.py` — Failed record persistence (critical jobs only)

## Assembly by Criticality
```python
# Critical job
handler = ErrorHandlerChain([BaseErrorHandler(logger), RetryHandler(), CircuitBreaker(), DeadLetterHandler(dlq_path)])

# Standard job
handler = ErrorHandlerChain([BaseErrorHandler(logger), RetryHandler()])

# Low priority job
handler = BaseErrorHandler(logger)
```
