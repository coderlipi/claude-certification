# Price one request on every model, normal and batch.
from types import SimpleNamespace
from cost_calc import cost_of
from prices import PRICES

# Step 1: a usage object, like the one on every reply (2,000 in, 500 out)
usage = SimpleNamespace(input_tokens=2000, output_tokens=500,
                        cache_creation_input_tokens=0, cache_read_input_tokens=0)

# Step 2: price it on each model, then again as a batch request
print(f"{'model':<20}{'one request':>14}{'1,000 requests':>16}{'1,000 in a batch':>18}")
for model in PRICES:
    one = cost_of(usage, model)
    bat = cost_of(usage, model, batch=True)
    print(f"{model:<20}${one:>12.5f}${one * 1000:>14.2f}${bat * 1000:>16.2f}")
