# System Design · Express review

**Exam** — Course questions, two or three reasoning questions and one architecture to draw.

- **Explain a concept** — Define it, trace one request and name one failure mode.
- **Defend a choice** — State the constraint, decision, trade-off and metric.
- **Draw** — Label the arrows, show the return path and mark what happens on failure.

## M2 · Load balancing

### Who receives the request?

- **Forward proxy** — Represents clients when they contact servers.
- **Reverse proxy** — Represents servers and hides backend addresses from clients.
- **Load balancer** — Selects a healthy target from a pool.
- **Application programming interface (API) gateway** — Applies authentication, rate limits and service routing.

- **Layer 4 (L4) · Transport**
  - Inspect Internet Protocol (IP) addresses, ports and the transport protocol.
  - Route Transmission Control Protocol (TCP) connections or User Datagram Protocol (UDP) flows with little application processing.
- **Layer 7 (L7) · Application**
  - Inspect Hypertext Transfer Protocol (HTTP) headers, host, path or cookies.
  - Route /orders and /videos separately at the cost of extra processing.

- **Encrypted traffic** — Port 443 alone does not reveal the path.
- **Transport Layer Security (TLS) termination** — Decrypt HTTP Secure (HTTPS) at the balancer to inspect paths and centralize certificates.
- **Internal encryption** — Establish a second TLS connection to the backend when required.

### Which backend wins?

| Algorithm            | Decision                           | Watch out for                            |
| -------------------- | ---------------------------------- | ---------------------------------------- |
| Round robin          | Rotate A → B → C                   | Equal counts can hide unequal work       |
| Weighted round robin | Give faster targets more turns     | Weights describe capacity, not live load |
| Least connections    | Pick the fewest active connections | One connection can carry many requests   |
| IP hash              | Map a client address to a target   | Shared addresses create hotspots         |
| Random               | Sample a target                    | Short runs may be uneven                 |
| Least response time  | Prefer recent fast responses       | Stale measurements mislead               |

- **Connection vs request** — Two connections carrying 100 and 2 requests give a 100:2 split even with one connection per server.
- **Sticky sessions** — Reuse a target via a cookie or address mapping.
  - Local session state disappears if that target fails.
  - Stateless application instances can resume sessions from a replicated shared store.

### Availability and cloud routing

```text
Client → Domain Name System (DNS) lookup → public load balancer
HTTPS listener :443 → path rule → target group → healthy instance
  /products → Product A or B       /orders → Order A or B
Instances → private session store and database
```

- **Listener** — Accepts a protocol and port.
- **Target group** — Pool with its own health checks.
  - Active check → periodically request /health and expect 200.
  - Passive check → count failures during real traffic.
  - Example → check every 30 s, timeout after 5 s, remove after three failures and restore after three successes.
- **Failover** — Route new work away from failed targets.
  - Use redundant balancers and multiple availability zones within a region.
  - Keep spare capacity for a zone failure.
- **Autoscaling** — Add or remove instances as demand changes.
  - Wait for readiness before admitting a new target.
  - Drain existing requests before stopping a target.
- **Cloud choices**
  - Application Load Balancer → L7 websites and APIs.
  - Network Load Balancer → L4 traffic.
  - Gateway Load Balancer → network appliances.
  - Classic Load Balancer → legacy deployments.
  - Internal balancer → private callers only.
  - Security groups → allow backend traffic from the balancer on the application port.

### Deployment and diagnosis

- **Blue-green** — Switch between two ready environments and route back on regression.
- **Canary** — Send 5% to the new version, compare errors and latency, then expand or roll back.
- **Observability**
  - Metrics quantify throughput, errors, healthy targets and latency.
  - Logs identify individual failures.
  - Traces locate time spent across services and database calls.
  - p50 is the median, p95 of 150 ms means about 95% finish within 150 ms, and p99 exposes the slow tail.
- **Failure response**
  - Traffic spike → rate-limit callers, cache repeated reads and scale out.
  - Slow database → inspect traces, queries and indexes before adding more callers.
  - 404 → wrong route or missing resource.
  - 502 → upstream connection failed or response invalid.
  - 504 → upstream timed out.

### NGINX and TP 01 · Load test

- **Routing** — `listen` accepts traffic, `upstream` names a pool and `proxy_pass` forwards requests.
- **Selection** — Default round robin, `weight=3` for extra turns or `least_conn;` for least connections.
- **Passive failure handling** — `max_fails=3 fail_timeout=10s` marks a target unavailable for 10 s after three qualifying failures within 10 s.
- **TP 01** — Compare one server on 8081 with NGINX on 8080 distributing across 8081–8083.
  - 500 attempts in 2 s → 250 attempts/s.
  - Successful throughput = successful responses / elapsed seconds.
  - Mean latency = sum of individual durations / measured calls.
  - 20 concurrent calls at 50 ms each → ideal ceiling of 20 / 0.05 = 400 calls/s.
  - More backends cannot overcome a client bottleneck.

## C01 · GraphQL and TP 02

### Read a schema and predict the response

- **Representational State Transfer (REST)** — Resource endpoints usually return server-defined representations.
- **GraphQL** — A typed schema lets the caller select nested fields, usually through one endpoint.
  - Over-fetching → receiving unnecessary fields.
  - Under-fetching → needing extra requests for missing relationships.
  - One network request can still trigger many database calls.

| Root operation | Purpose                           | Spring controller mapping |
| -------------- | --------------------------------- | ------------------------- |
| Query          | Read a snapshot                   | @QueryMapping             |
| Mutation       | Change data and select the result | @MutationMapping          |
| Subscription   | Receive events over time          | @SubscriptionMapping      |

- **Type system**
  - Scalars → Int, Float, String, Boolean and ID (identifier).
  - Object → named fields with types and optional arguments.
  - Enum → one allowed value from a fixed set.
  - Input → structured argument for a field or mutation.
  - Interface → shared fields across implementing types.
  - Union → one of several object types.
- **Nullability**
  - `[Video]` → list and items may be null.
  - `[Video!]` → list may be null, items cannot.
  - `[Video]!` → list required, items may be null.
  - `[Video!]!` → neither may be null, but an empty list is valid.

**Practice contract** — Assume `video(id: ID!): Video` and a creator with a name.

```graphql
query Watch($id: ID!) {
  video(id: $id) {
    title
    creator {
      name
    }
  }
}
```

- **Variables** — Send `{"id":"42"}` separately as JavaScript Object Notation (JSON).
- **Execution** — Parse → validate fields and arguments → run resolvers → return selected fields under `data`.
  - A resolver computes a field using its parent, arguments and request context.
  - Unknown fields fail validation before execution.
  - A resolver failure can return partial data plus `errors`.
  - A null non-nullable field propagates up to the nearest nullable parent.
- **N+1 problem** — One list query plus one creator lookup per video gives 101 reads for 100 videos.
  - Batch distinct creator IDs and reuse results within the request.

## C02 · Caching

### Where to cache

- **Read-heavy workload** — One write followed by millions of repeated reads can exhaust the database connection pool.
  - Waiting requests accumulate, time out and trigger retries that amplify overload.
  - Cache frequently reused, expensive reads that tolerate bounded staleness.
  - Avoid low-reuse scans and stale authorization or balance decisions.
- **Memory hierarchy** — Registers → processor caches → random-access memory (RAM) → solid-state drive (SSD) → hard disk drive (HDD).
- **Application layers**
  - Browser → reuse a local response.
  - Content delivery network (CDN) → serve content from a nearby edge location and fetch from origin on a miss.
  - In-process map → fast local lookup but inconsistent copies across instances.
  - Redis → shared in-memory cache with a network hop.
  - Database buffer pool → reuse pages while still processing queries.

### Hit ratio and capacity

- **Hit** — Usable cached value found.
- **Miss** — Fetch from the source if needed.
- **Hit ratio** — h = hits / (hits + misses).
- **Database reads per second** — incoming reads × (1 − h), assuming one database read per miss.
- **Required hit ratio** — 1 − database capacity / incoming rate, bounded below by zero.
  - At 500,000 reads/s and capacity 10,000/s, target at least 98%.
  - At 99% only 5,000 reads/s reach the database.
  - At 99.9% only 500 reads/s remain.

### Read and write strategies

| Pattern                   | Data path                                              | Main cost or risk                           |
| ------------------------- | ------------------------------------------------------ | ------------------------------------------- |
| Cache-aside               | App checks cache, loads database on miss, fills cache  | First miss is slow and app owns consistency |
| Read-through              | Cache loads on behalf of the app                       | Requires a configured loader                |
| Write-through             | Write through cache to persistent store before success | Higher write latency                        |
| Write-behind / write-back | Acknowledge cache write, persist later                 | Pending writes may be lost or reordered     |
| Write-around              | Write directly to storage and invalidate stale copies  | Next read misses                            |

- **Key design** — Include tenant, resource ID, version and any locale or permission scope that changes the result.
- **Time to live (TTL)** — Short TTL improves freshness but increases misses.
- **Invalidation** — On a successful database update, remove or refresh affected keys, including cached lists.
- **Stampede** — Many simultaneous misses overwhelm the origin.
  - Randomize expirations with jitter across keys.
  - Coalesce concurrent reloads for the same hot key.

### Eviction vs expiration

- **Expiration** — A deadline makes a key invalid.
- **Eviction** — Memory pressure forces a victim choice even for valid entries.

**Trace** — Capacity three, insert A, B, C, read A again, then insert D.

| Policy                      | Victim         | Key distinction                    |
| --------------------------- | -------------- | ---------------------------------- |
| First in, first out (FIFO)  | A              | Oldest insertion                   |
| Least recently used (LRU)   | B              | Oldest last access                 |
| Most recently used (MRU)    | A              | Newest last access                 |
| Least frequently used (LFU) | B or C         | Lowest frequency, tie-break needed |
| Random                      | Any            | Cheap, ignores popularity          |
| TTL-based                   | Nearest expiry | Need deadlines to decide           |

- **Cache pollution** — A one-time scan can evict a hot LRU working set.
- **Size matters** — A large object can displace many smaller useful entries.
- **Evaluate** — Track hit ratio, bytes served, eviction rate, origin load and p95 latency together.

## C03 · gRPC and Protocol Buffers

### Follow a remote call

- **Remote procedure call (RPC)** — Invoke a method on another process through a local client stub.
- **gRPC** — Uses HTTP/2 multiplexing and binary Protocol Buffers (Protobuf) in these labs.
- **Contract** — A shared `.proto` defines messages and service methods for clients and servers in different languages.
  - `double amount = 1;` → field type, name and wire tag, not a default amount.
  - Keep field numbers stable and reserve deleted tags.
  - `repeated Video videos = 1;` packs multiple values into one message.
  - `stream` changes how many messages can travel in a direction.

| Bank method        | Request → response               | Pattern                 |
| ------------------ | -------------------------------- | ----------------------- |
| convert            | Request → Response               | Unary                   |
| getCurrencyStream  | Request → stream Response        | Server streaming        |
| performStream      | stream Request → Response        | Client streaming        |
| fullCurrencyStream | stream Request → stream Response | Bidirectional streaming |

1. Compile the contract with `protoc` and the gRPC plugin.
2. Implement and register the generated server base class.
3. Create a client channel and a blocking or asynchronous stub.
4. Serialize the request, transmit it, decode it and invoke the service.
5. Send results with `onNext`, then finish with `onCompleted` or terminate on failure with `onError`.

- **Failure semantics** — A deadline can expire after a server has committed a change.
- **Retry safety** — Retry a write only with idempotency protection or equivalent guarantees.
- **API choice** — GraphQL for client-selected views, gRPC for typed service calls and REST for resource-oriented HTTP endpoints.

### TP 03 · Three services

- **Bank** — Unary currency conversion via a blocking stub on port 5555.
- **Customer** — Map entities to messages and return several customers in one response.
- **Media** — HTTP controller → service client → gRPC stub → Media server on 9090.
  - `getCreatorVideos` returns a single VideoStream message containing a list.
  - The name VideoStream does not make it server streaming.

## C04 · Bloom filters

### Membership test

1. Allocate m zero bits for n expected distinct keys and choose k hash functions.
2. Insert a key by setting its k positions to one.
3. Query the same positions with the same hash functions.
   - At least one zero → definitely absent from the represented set.
   - All ones → possibly present because different keys can set the same bits.
4. Confirm positives against an exact source whenever a wrong answer matters.

- **False positive** — An absent key passes the test.
- **No false negatives** — Requires complete insertion, consistent hashing and intact bits.
- **Unsafe deletion** — Clearing a shared bit can hide a different key.
- **Cost** — O(k) insert and lookup with m bits of packed storage and no stored values.

### Size the filter

- **Target false-positive probability p** — Use a fraction such as 0.01 for 1%.
- **Bits** — m = ceil(−n ln(p) / (ln 2)²).
- **Hash count** — k ≈ (m/n) ln 2, rounded to a positive integer.
- **Estimated false-positive rate** — (1 − exp(−kn/m))ᵏ.
- **Packed bytes** — ceil(m/8).
- **Example** — 1,000 keys at 1% → 9,586 bits, 7 hashes and 1,199 bytes.
- **Trade-off** — Too few hashes leave collisions, too many saturate the array and increase work.

### Variants and use cases

| Structure      | Mechanism                                                   | Limitation                                 |
| -------------- | ----------------------------------------------------------- | ------------------------------------------ |
| Standard Bloom | Shared bits                                                 | Cannot safely clear a bit                  |
| Counting Bloom | Increment and decrement counters for known insertions       | Extra memory and overflow risk             |
| Scalable Bloom | Add layers as capacity grows and tighten error budgets      | Check every layer before declaring absence |
| Cuckoo filter  | Store fingerprints in two candidate buckets with relocation | Insertions can fail under high load        |

- **Spark join** — Build a filter from the smaller side, discard definite nonmatches on the large side of an inner join, then join survivors exactly.
- **Username availability** — A positive triggers an exact lookup and a unique constraint protects concurrent registration.
- **Negative lookup protection** — Skip the database only if the filter covers every valid key.

### TP 04 · Safe training-data deduplication

| Bloom answer | Exact check           | Action                                          |
| ------------ | --------------------- | ----------------------------------------------- |
| Negative     | Skip preliminary read | Atomically insert if absent                     |
| Positive     | Key exists            | Count a duplicate                               |
| Positive     | Key absent            | Count a false positive and try atomic insertion |

- **Correctness** — Only the worker that wins the insertion accepts the record.
- **Risk** — Dropping every Bloom positive silently removes new training examples.
- **Recovery** — Rebuild from durable IDs and bypass incomplete filters until ready.
- **Lab result** — 100,000 records, 90,000 unique IDs and 10,000 duplicates.
  - 10,157 exact reads − 10,000 duplicates = 157 false positives.
  - 157 / 90,000 ≈ 0.174% observed during filling.
  - 89,843 avoided reads × 50 microseconds ≈ 4.49 seconds of gross savings.
  - More duplicates mean fewer skipped reads and less benefit from the filter.

## Architecture practice · Draw from memory

### 1 · Product lookup with failover

**Prompt** — Return product details and current stock even if one server fails.

```text
Client → gateway → load balancer
                    ├─ 30% → S1 ─┐
                    ├─ 30% → S2 ─┼→ shared product cache
                    └─ 40% → S3 ─┘          │ miss
                                            ↓
Product service → Stock service       Product database
```

- **Read path** — Web handler → service → cache → data access object (DAO) on miss.
- **Return path** — Fill cache on a database hit, check live stock and return the combined response.
- **Failure** — Remove S3 and renormalize the remaining weights to 50/50.
- **Capacity** — Each survivor must handle 50 instead of 30 calls per 100, about 67% more.

### 2 · Reject nonexistent IDs cheaply

```text
Client → API server → in-memory Bloom filter
                      ├─ negative and complete → 404
                      └─ possible match → Redis
Redis ─┬─ hit → 200
       └─ miss → database ─┬─ found → fill Redis → 200
                           └─ absent → 404
```

- **Invariant** — Bloom must represent all valid database keys, including keys evicted from Redis.
- **Creation** — Update every serving filter before making a key visible or bypass stale filters.
- **Outage** — An unavailable database leaves existence unknown, so return a temporary failure such as 503.
- **Protocol** — The gRPC equivalent of a missing resource is NOT_FOUND.

### 3 · Streaming platform

**Practice reconstruction from a classmate's sketch** — Separate browsing, playback and ingestion.

```text
TV / web / mobile → balancer → GraphQL gateway
                                ├─ gRPC → User and Billing
                                ├─ gRPC → Catalog → Bloom → Redis → database
                                ├─ gRPC → Recommendations
                                └─ gRPC → Playback → authorize → signed link

Client → CDN ─┬─ hit → video segment to client
              └─ miss → object storage → CDN → client

Upload → object storage → Kafka event → transcoding workers
       → encoded segments in object storage → publish catalog entry
```

- **Browse** — Authenticate the token, rate-limit callers and fetch only fields requested by that screen.
- **Play** — Check access rights before issuing the signed link.
- **Upload** — Publish a file reference and make retries safe with a unique video, version and resolution key.
- **Storage** — Use transactions for billing, partition viewing history by user and replicate for availability.
- **Consistent hashing** — Limit key movement as servers join or leave.

## Three reasoning questions · Cover the answers first

1. **Why is one target overloaded despite equal connection counts?**
   - Persistent connections carry different request volumes.
   - Try L7 request balancing if the application protocol allows it.
   - Compare per-target throughput and p95 against extra proxy processing.
2. **Why do newly created products return 404 on only one server?**
   - That server's Bloom filter may lag behind the database.
   - Bypass it during rebuild and monitor rejected IDs and extra database traffic.
3. **Why does adding servers fail to speed up a GraphQL video list?**
   - N+1 creator queries can leave the database saturated.
   - Batch distinct keys and compare database calls per page and p95.
   - Request-scoped batching adds coordination but avoids leaking results between users.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
