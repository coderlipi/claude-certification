# Step 1: what each way of reaching Claude supports
PLATFORMS = {
    "first_party": {"batches": True, "code_exec": True,
                    "fallbacks": True},
    "foundry_anthropic": {"batches": False, "code_exec": True,
                          "fallbacks": False},
    "foundry_azure": {"batches": False, "code_exec": False,
                      "fallbacks": False},
    "bedrock": {"batches": False, "code_exec": False,
                "fallbacks": False},
}
ORDER = ["first_party", "foundry_anthropic",
         "foundry_azure", "bedrock"]


# Step 2: only a platform that has every feature we use
def allowed(needs):
    return [p for p in ORDER
            if all(PLATFORMS[p][f] for f in needs)]


# Step 3: the kind of failure decides if we may fail over
def may_fail_over(error_kind):
    return error_kind in {"rate_limit", "server_5xx", "timeout"}


# Step 4: ask the router three questions
print("chat only    ->", allowed(set()))
print("code exec    ->", allowed({"code_exec"}))
print("batch jobs   ->", allowed({"batches"}))
for kind in ["rate_limit", "refusal", "length"]:
    print("fail over on", kind, "->", may_fail_over(kind))
