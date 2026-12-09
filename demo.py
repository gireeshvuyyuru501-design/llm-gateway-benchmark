from time import perf_counter

CASES = [('total', '42'), ('currency', 'USD'), ('status', 'pending')]
PRICES = {'fast_fixture': 1, 'backup_fixture': 2}

def fast_fixture(query):
    if query == 'currency':
        raise TimeoutError('fixture timeout')
    return {'total': '42', 'status': 'posted'}[query]

def backup_fixture(query):
    return dict(CASES)[query]

def run(query, budget, providers):
    spent = 0
    for name, provider in providers:
        if spent + PRICES[name] > budget:
            continue
        spent += PRICES[name]
        try:
            return provider(query), name, spent
        except TimeoutError:
            continue
    return None, None, spent

def benchmark(label, providers):
    correct = cost = 0
    durations = []
    for prompt, expected in CASES:
        start = perf_counter()
        actual, provider, spent = run(prompt, 3, providers)
        durations.append((perf_counter() - start) * 1000)
        correct += actual == expected
        cost += spent
        print(label, prompt, provider, actual)
    print(f"{label}: {correct}/{len(CASES)} correct, p95={max(durations):.3f}ms, "
          f"fixture credits per correct answer={cost / correct:.2f}")
    return correct

if __name__ == '__main__':
    fast = ('fast_fixture', fast_fixture)
    backup = ('backup_fixture', backup_fixture)
    assert benchmark('fast then fallback', [fast, backup]) == 2
    assert benchmark('backup only', [backup]) == 3
    assert run('currency', 1, [fast, backup]) == (None, None, 1)
    print('PASS: fallback, scoring, and budget enforcement; providers and costs are fixtures')
