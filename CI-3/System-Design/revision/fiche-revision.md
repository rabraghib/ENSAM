# System Design · Full revision guide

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

#### M2 Compose example · Two containers

```nginx
upstream backend_servers {
    server backend1:80 weight=3 max_fails=3 fail_timeout=10s;
    server backend2:80 weight=1 max_fails=3 fail_timeout=10s;
}
server {
    listen 80;
    location / {
        proxy_pass http://backend_servers;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

- Docker maps host port 8080 to container port 80.
- Headers preserve the host, immediate peer address, proxy chain and original scheme.
- Trust forwarded addresses only from known proxies.
- Run these commands in the M2 Compose directory.

```sh
docker compose up -d
docker compose ps
docker compose exec loadbalancer nginx -t
curl http://localhost:8080/
docker compose stop backend1
curl http://localhost:8080/
docker compose start backend1
docker compose logs loadbalancer
```

- Repeat requests before, during and after the outage.
- Expect roughly three out of four calls to reach backend1 while both targets are healthy.
- Passive detection can expose initial failures before the target is excluded.

#### Spring Web experiment · Three host processes

1. Build with `./mvnw clean package -DskipTests`.
2. Start three copies in separate terminals using ports 8081, 8082 and 8083.
   - In PowerShell set `$env:INSTANCE_ID="A"` before starting the first copy and use B and C for the others.
3. In the NGINX pool use `host.docker.internal:8081` and the other two host ports.
4. Compare the direct and balanced runs with identical concurrency.

```sh
java -jar target/lab01-0.0.1-SNAPSHOT.jar --server.port=8081
# Run these from the client directory in another terminal
javac LoadTestClient.java
java LoadTestClient http://localhost:8081/products/1 500 20
java LoadTestClient http://localhost:8080/products/1 500 20
```

- The controller binds the path variable in `/products/{id}`.
- `Thread.sleep(50)` simulates work and `servedByInstance` identifies the process.
- `AtomicInteger.incrementAndGet()` protects each process's counter across threads.
- Repeat with 2,000 attempts and 20 threads, stop B and compare errors, per-instance counts and successful throughput.
- A shared machine can limit all three instances at once.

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

### C01 · Book schema and selection

```graphql
type Book {
  uuid: ID!
  title: String
  Reviews: [Review]
  inventory: Inventory
}
type Review {
  id: ID
  txt: String
  stars: Int
}
type Inventory {
  qty: Int
}
type MyQuery {
  getBook(uuid: ID!): Book
  search(q: String): [Book]
}
schema {
  query: MyQuery
}
```

```graphql
query {
  getBook(uuid: "A123") {
    title
    Reviews {
      stars
    }
    inventory {
      qty
    }
  }
}
```

- Match the capital R in Reviews exactly.
- Under `data.getBook`, expect a title, a Reviews array of star ratings and inventory with qty.
- The server omits uuid and txt because the client did not select them.
- The video lab uses Float for some identifiers, while ID conveys identifier semantics in a new schema.

### Worked response to the earlier Watch query

```json
{ "data": { "video": { "title": "Systems", "creator": { "name": "Sam" } } } }
```

- A scalar is a leaf, so `title { name }` is invalid.
- An object needs a selection set, so `creator` alone is invalid.
- If `creator` is nullable and fails, preserve the title and return a null creator with an error path.
- Aliases distinguish two calls such as `first: video(id: "1")` and `second: video(id: "2")`.
- Fragments reuse field selections across compatible types.
- Limit query complexity and enforce access checks when resolving sensitive fields.

### TP 02 · Spring video service

1. Map `Video.creator` with `@ManyToOne` and `Creator.videos` with `@OneToMany(mappedBy="creator")`.
2. Create two `JpaRepository` interfaces for Java Persistence API access to H2 at `jdbc:h2:mem:video-db`.
3. Place `.graphqls` files in `src/main/resources/graphql/` and bind root fields to a Spring `@Controller`.
4. Enable `spring.graphql.graphiql.enabled=true` and test at `http://localhost:8090/graphiql`.
5. Bind `creatorById(id:22)` using `@Argument Long id`.
6. Map missing creators to an explicit GraphQL error with `DataFetcherExceptionResolverAdapter.resolveToSingleError`.

```graphql
mutation {
  saveVideo(video: { name: "RPC", creator: { name: "Sam" } }) {
    name
    creator {
      name
    }
  }
}
```

- The lab uses `name` on Video, unlike the illustrative `title` contract above.
- `VideoRequest` contains `CreatorRequest`, while `saveCreator` accepts a creator input directly.
- Keep input objects separate from persistence entities and map explicitly.
- For subscriptions enable WebFlux, configure `spring.graphql.websocket.path=/graphql` and publish a `Flux<Video>` to connected subscribers.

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

### Worked cache decisions

- **Approximate access times**
  - Registers under 1 ns, L1 around 1 ns, L2 around 3–10 ns and L3 around 10–20 ns.
  - RAM around 100 ns, SSD around 100 microseconds and HDD around 10 ms.
  - These are orders of magnitude, not guaranteed timings.
- **Read latency** — If every request pays 2 ms for cache lookup and a miss adds 80 ms, a 95% hit ratio gives 2 + 0.05 × 80 = 6 ms on average.
- **Example key** — `tenant:7:product:42:fr:v3` distinguishes language and schema version.
- **Redis walkthrough**
  - `GET product:42` → missing value triggers an application database read.
  - `SET product:42 "Camera" EX 60` → cache for 60 seconds.
  - `DEL product:42` → invalidate after a committed change.
- **Consistency race** — A reader can load old data just before a write and refill the cache after invalidation.
  - Check versions before accepting a refill or bypass the cache for strict reads.
- **Workload choices**
  - Read-through plus write-through centralizes loading and synchronous updates.
  - Write-around avoids polluting memory with rarely reread writes.
  - LFU protects consistently popular keys but stale counters may need aging.
  - MRU can help cyclic scans if the newest item is unlikely to be reused soon.
  - A TTL alone cannot guarantee enough free memory before expiration.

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

### Practice contract and implementation

```proto
syntax = "proto3";
option java_package = "org.xproce.stubs";
message Request { double amount = 1; string currency = 2; }
message Response { double result = 1; }
service BankService {
  rpc convert(Request) returns (Response);
  rpc getCurrencyStream(Request) returns (stream Response);
  rpc performStream(stream Request) returns (Response);
  rpc fullCurrencyStream(stream Request) returns (stream Response);
}
```

- `message` describes the payload and `service` lists callable operations.
- Use `google.protobuf.Empty` for no input payload and import `google/protobuf/empty.proto`.
- Import `google/protobuf/wrappers.proto` to wrap a scalar such as `google.protobuf.StringValue`.
- HTTP/2 streams share a connection and preserve message order within each direction of an RPC.
- A blocking Java stub handles unary and server-streaming calls.
- An asynchronous stub supports all four patterns and independent sends in bidirectional calls.

#### Bank server and client

- `mvn compile` generates Bank message classes and BankServiceGrpc from Bank.proto.
- Extend `BankServiceGrpc.BankServiceImplBase` and override `convert`.
- Build the immutable response with `newBuilder()`, setters and `build()`.
- For a successful unary call, send exactly one response before completion.

```java
Server server = ServerBuilder.forPort(5555)
    .addService(new BankGrpcService()).build().start();
server.awaitTermination();
```

```java
ManagedChannel channel = ManagedChannelBuilder
    .forAddress("localhost", 5555).usePlaintext().build();
var stub = BankServiceGrpc.newBlockingStub(channel);
try {
    var response = stub.convert(request);
} finally {
    channel.shutdown();
}
```

#### Customer and Media

- **Customer** — `mvn validate package` generates CustomerServiceGrpc and CustomerServiceOuterClass.
  - Inject CustomerRepository and CustomerMapper into the `@GrpcService`.
  - `getAllCustomers` maps entities using `fromCustomer` and collects results using `addAllCustomers`.
  - `getCustomerById` looks up and maps one entity.
  - `saveCustomer` maps the request to an entity before saving.
- **Media** — Both mediaserver and mediaclient depend on the shared Maven proto module.
  - Server → set `grpc.server.port=9090`, register `@GrpcService` and test the imported contract with BloomRPC.
  - Client → bind `@GrpcClient("mediaserver")` to `grpc.client.mediaserver.address=static://localhost:9090`.
  - Use `grpc.client.mediaserver.negotiationType=plaintext` only for the local exercise.
  - `POST /addVideo` → VideoController → VideoServiceClient → uploadVideo → returned Protobuf Video → mapper → VideoDto.
  - `getVideo` and `getCreator` retrieve individual records.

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

### Worked filter trace and extensions

- **Toy example** — Insert A at positions 1, 4, 6 and B at 2, 4, 7.
  - C probes 1, 2, 7 → false positive if C was never inserted.
  - D probes 1, 3, 7 → definitely absent because position 3 is zero.
  - Clearing position 4 to delete A also breaks B.
- **Counting Bloom** — A counter at position 4 goes from 2 to 1 after deleting A once.
  - Decrement only for an occurrence known to exist.
  - A counter with b bits holds at most 2ᵇ − 1.
- **Scalable Bloom** — For independent layers with rates pᵢ, the total rate is 1 − ∏(1 − pᵢ).
  - A safe upper bound is the sum of the layer budgets.
  - Budgets 0.5%, 0.25%, 0.125% and so on stay within 1%.
- **Cuckoo lookup and insertion**
  - Compute fingerprint f and bucket i₁ from the key.
  - Compute i₂ = i₁ XOR hash(f), where XOR means exclusive OR.
  - Search both buckets for f.
  - If both are full, displace a fingerprint to its alternate bucket and stop after a bounded number of kicks.
  - In the lecture example 5E replaces 77 in bucket 0 and 77 moves to 0 XOR 3 = 3.
  - Longer fingerprints decrease collision probability at the cost of more bits per entry.
  - The expression 8nf/m on C04 slide 38 can exceed one and should not be treated as a general probability.

### Reproduce the lab

```sh
python generate_dataset.py --preset sample
python generate_dataset.py --unique 90000 --duplicates 10000 --seed 42
```

- Use the record ID as identity and compare the incoming stream against the expected retained records.
- The eight-row sample repeats r002 and r001 on rows 4 and 7.
- Compare `processBaseline` and `process` on the same ordered records with fresh state.
- Size for 90,000 distinct keys at 1% → 862,700 positions and 7 hashes.
- Use `Math.floorMod(h1 + (long) i * h2, m)` with nonzero h2 to derive bounded indices from two hashes.
- A Java boolean array is not guaranteed to use one bit per entry.
- The filter adds memory because the exact store remains necessary.
- The lab's illustrative runtimes are 5,300 ms baseline and 700 ms with Bloom.
- An initially empty filter explains why the observed rate is lower than the final design target.
- For a fixed-load test, prefill the filter and probe 10,000 known absent IDs without inserting them.
- Divide false positives by absent probes, excluding genuine duplicates.

#### When does the filter pay off?

- With duplicate fraction d and false-positive rate p, expected skipped reads ≈ N × (1 − d) × (1 − p).
- At 90% duplicates, 100,000 records and p = 1%, this saves about 9,900 reads.
- The filter pays off when saved read time exceeds hashing, maintenance and synchronization costs.
- With zero lookup delay, hashing can make the filtered run slower.
- For parallel workers, a separate check followed by an insert permits races.
- Use a durable unique key or an atomic insert-if-absent and update the filter after successful admission.
- A process-local concurrent map protects one process but cannot coordinate separate machines.
- Record the dataset version, seed, ordering, parameters and output counts before comparing timings.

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

### Defend your diagram

- **Product** — Bind the ID in `SELECT * FROM Product WHERE id = ?` rather than constructing a query from input.
  - A cached product description does not establish current stock.
  - A single reverse proxy can implement both gateway rules and balancing.
- **Membership** — For a Redis miss, only the authoritative store can distinguish a missing cache entry from a false positive.
  - If node-local filters differ, compare their versions and sample rejected IDs against the database.
- **Streaming** — Keep large video files off the GraphQL and gRPC request path.
  - Playback events feed viewing history and recommendations separately from upload events.
  - A CDN miss fetches the segment from the origin and caches it for future viewers.
  - Sharding splits different records across nodes while replication copies the same records to multiple nodes.
  - A failed recommendation service can degrade to a popular list without bypassing billing checks.

### Compare web service styles from the board

| Style                                | Typical representation                    | Selection rule                          |
| ------------------------------------ | ----------------------------------------- | --------------------------------------- |
| Simple Object Access Protocol (SOAP) | Extensible Markup Language (XML) envelope | Contract-driven integration             |
| REST                                 | JSON or XML                               | Resource operations over HTTP           |
| GraphQL                              | Typed query and JSON result               | Caller chooses nested fields            |
| gRPC                                 | Protobuf messages over HTTP/2             | Typed calls or streams between services |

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
