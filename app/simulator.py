from algorithms.lru import LRUCache
from algorithms.lru_sc import LRUSC

def run_simulation(trace, cache_size, algorithm):

    cache = LRUCache(cache_size) if algorithm == "LRU" else LRUSC(cache_size)
    trace_log = []

    for page in trace:
        cache_before = list(cache.cache.keys())

        # Access page (algorithm updates hits/misses internally)
        hit = page in cache.cache
        evicted = None

        if not hit and len(cache.cache) >= cache.capacity:
            evicted = next(iter(cache.cache))

        cache.access(page)
        cache_after = list(cache.cache.keys())

        if hit:
            trace_log.append(
                f"Request {page} → ✅ Cache Hit → Moved to most recent → Cache = {cache_after}"
            )
        else:
            if evicted:
                trace_log.append(
                    f"Request {page} → ❌ Cache Miss → Evicted {evicted} → Cache = {cache_after}"
                )
            else:
                trace_log.append(
                    f"Request {page} → ❌ Cache Miss → Added {page} → Cache = {cache_after}"
                )

    total = cache.hits + cache.misses

    return {
        "cache_hits": cache.hits,
        "cache_misses": cache.misses,
        "hit_ratio": round(cache.hits / total, 3),
        "miss_ratio": round(cache.misses / total, 3),
        "trace": trace_log
    }
