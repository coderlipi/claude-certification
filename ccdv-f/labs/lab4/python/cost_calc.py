"""Turn a usage object into dollars."""
from prices import PRICES, BATCH_DISCOUNT


def cost_of(usage, model, batch=False):
    # Step 1: look up the rates for this model
    p = PRICES[model]

    # Step 2: read the four token counts (cache fields can be missing, so default to 0)
    plain = usage.input_tokens
    written = getattr(usage, "cache_creation_input_tokens", 0) or 0
    read = getattr(usage, "cache_read_input_tokens", 0) or 0
    out = usage.output_tokens

    # Step 3: tokens times rate, divided by one million
    dollars = (plain * p["input"] + written * p["write"]
               + read * p["read"] + out * p["output"]) / 1_000_000

    # Step 4: batch requests cost half
    return dollars * BATCH_DISCOUNT if batch else dollars


def cost_without_cache(usage, model):
    # What the same request would cost if nothing was cached:
    # every input token (plain + written + read) is billed at the normal input rate.
    p = PRICES[model]
    total_in = (usage.input_tokens + (usage.cache_creation_input_tokens or 0)
                + (usage.cache_read_input_tokens or 0))
    return (total_in * p["input"] + usage.output_tokens * p["output"]) / 1_000_000
