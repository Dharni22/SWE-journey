# Day 6: What happens when you type a URL

## The URL itself

https://www.example.com:443/products?id=5#reviews
└─┬─┘   └──────┬──────┘ └┬┘└───┬───┘└─┬──┘└──┬──┘
scheme      host        port  path   query  fragment

- **scheme** — which protocol to speak. http or https.
- **host** — which machine to talk to. Gets turned into an IP by DNS.
- **port** — which door on that machine. 443 for https, 80 for http.
  Usually left out because it is implied by the scheme.
- **path** — which resource on that server.
- **query** — parameters sent to the server. ?id=5 means "give me the
  product with id 5". Used for searching, filtering, paging.
- **fragment** — a position marker. #reviews tells the browser to scroll
  to the element with that id. It is NEVER sent to the server.

## 1. DNS

DNS turns the website's name into an IP address:

    www.example.com  →  172.66.147.243

Computers route by numbers, not names. My device's name is not involved.

The browser asks in order and stops at the first answer: its own cache,
then the OS cache, then a resolver. If nobody knows, the resolver walks
the hierarchy: root servers → .com servers → example.com's own server.

Every answer has a TTL saying how long it can be cached. That is why DNS
changes take hours to spread.

DNS often returns several addresses, both IPv4 and IPv6. These are two
different addressing systems running in parallel, not backups of each
other. IPv4 ran out of addresses, so IPv6 was created with far more.
The multiple addresses inside each are redundancy and load spreading.

curl races an IPv4 and an IPv6 address at the same time and keeps
whichever answers first, so a broken route does not make me wait.

## 2. TCP

TCP builds a reliable, ordered connection on top of an unreliable
network. It starts with a three-way handshake:

    1. Client → SYN        "can we talk?"
    2. Server → SYN-ACK    "yes, and can we?"
    3. Client → ACK        "yes"

The server combines its own request with the acknowledgement of mine,
which is why it is three messages and not four.

This happens in the operating system, below curl. That is why curl shows
only one line: "Connected to example.com (172.66.147.243) port 443".
Those three packets already happened.

## 3. TLS

TLS does two jobs, and both are needed:

- **Encryption** — nobody in between can read the traffic.
- **Identity** — the server proves it really is example.com.

Encryption without identity is useless: I would have a perfectly private
conversation with an attacker.

During the handshake, ALPN also negotiates which HTTP version to use.
curl offered h2 and http/1.1, and the server chose h2.

The server presents a certificate containing a public key, and proves it
holds the matching private key. My browser checks that the certificate
was signed by a Certificate Authority already in my machine's trust
store. Same public/private key idea as my GitHub SSH key.

### What I found on my work laptop

The certificate for example.com was issued by Zscaler, not by
example.com's real CA:

    subject: CN=example.com; O=Zscaler Inc.
    issuer:  CN=Zscaler Intermediate Root CA

My company intercepts HTTPS. Zscaler terminates the connection, decrypts
it, inspects it, then makes its own connection onward, generating a fake
certificate for each site.

It works because IT installed Zscaler's root certificate into my trust
store. On a personal machine this would throw a security warning,
because it is exactly what a man-in-the-middle attack looks like.

I confirmed it by running curl three days apart: the certificate's issue
and expiry dates had changed. Real certificates do not change like that.
Mine had been generated hours before my request.

This taught me what TLS actually guarantees. Not "nobody can intercept
this", but "my machine verified a certificate signed by someone in my
trust store". Change what is in the trust store and you change who can
intercept.

## 4. HTTP request

    GET / HTTP/2
    Host: example.com
    User-Agent: curl/8.5.0
    Accept: */*

- **Method** — GET to fetch, POST to submit, PUT, DELETE
- **Path** — what I want
- **Headers** — extra information about the request

The Host header exists because one IP address often serves hundreds of
websites. The IP alone cannot say which one I meant.

In HTTP/2 the request is binary and uses pseudo-headers (:method,
:path, :authority). :authority replaces the Host header.

## 5. Server side

The request passes through several layers:

    load balancer → web server → application code → cache? → database?

The load balancer picks one of many identical servers. The application
runs my request, may read from a cache or a database, and builds a
response.

In my curl output the response never reached example.com's real server:

    server: cloudflare
    cf-cache-status: HIT
    cf-ray: ...-MAA

Cloudflare served it from cache at its Chennai edge (MAA). The origin
server was never contacted.

## 6. HTTP response

    HTTP/2 200
    content-type: text/html; charset=utf-8
    age: 3502
    alt-svc: h3=":443"; ma=86400

- **Status code** — 200 found it, 404 no such path, 500 server broke
- **Headers** — how to read the body, how long to cache it
- **Body** — the HTML

Headers come with every response, not only with 200.

alt-svc is the server advertising "I also speak HTTP/3 on port 443, for
the next 86400 seconds". HTTP/3 runs over QUIC on UDP, which merges the
TCP and TLS handshakes into one and avoids one lost packet stalling
everything else.

## 7. Rendering

The browser parses the HTML into a tree, then discovers it needs more
things: CSS, JavaScript, images, fonts. Each one is a separate request,
often to a CDN.

example.com's HTML contains:

    <script src=/s.js></script>

So a browser would immediately fire a second request for /s.js. One page
view is rarely one request — usually dozens.

## Where each stage breaks

| Symptom                      | Stage           |
|------------------------------|-----------------|
| Site can't be reached        | DNS             |
| Connection hangs             | TCP             |
| Certificate warning          | TLS             |
| 404                          | wrong path      |
| 500                          | server code     |
| Page loads but looks broken  | CSS request     |




## DNS caching and TTL

Every DNS answer comes with a TTL — a number of seconds saying how long a
cache may keep it before asking again.

Caching exists because without it, every page load would walk the whole
hierarchy (root → .com → authoritative). The root servers would collapse,
and every page would wait three network round trips before connecting.

### Why changes take hours

DNS has no way to say "forget what I told you". There is no invalidation
message. Caches only re-ask when their own timer runs out, so they keep
serving the old answer, unaware anything changed.

Worse, caches are stacked — browser, OS, ISP resolver — each with its own
independent timer. So the real delay can be longer than one TTL.

During that window, traffic splits: people whose cache expired get the new
address, people whose cache is still valid get the old one.

### What engineers do before a planned move

1. Two days ahead, drop the TTL from 86400 (24h) to 300 (5 min)
2. Wait a full old-TTL period so every cache picks up the short TTL
3. Make the real change — caches now drop it within 5 minutes
4. Afterwards, raise the TTL back up

Skipping step 1 is why migrations get described as "propagation taking 48
hours".

Trade-off: low TTL = fast changes, more queries. High TTL = fast lookups,
slow changes.

### What I observed with dig

Ran `dig github.com` repeatedly over 47 seconds:

| Time     | TTL | Query time | IP               |
|----------|-----|------------|------------------|
| 03:12:17 | 41  | 1 ms       | 135.235.149.144  |
| 03:12:43 | 16  | 1 ms       | 135.235.149.144  |
| 03:12:58 | 1   | 1 ms       | 135.235.149.144  |
| 03:13:04 | 60  | 42 ms      | 4.187.247.160    |

- TTL counted down 41 → 16 → 1 with no network traffic. 1 ms means it came
  from the local cache.
- When it hit zero the resolver discarded it and asked properly: query time
  jumped to 42 ms (a real round trip), TTL reset to 60 (GitHub's full value),
  and the IP was different.
- GitHub rotates addresses, which is why they run a 60-second TTL. With a
  24-hour TTL that rotation would be impossible.

I saw three different IPs for github.com across one week:
20.207.73.82, 135.235.149.144, 4.187.247.160.

### Reading dig output

    github.com.    60    IN    A    4.187.247.160
                   └┬┘  └┬┘  └┬┘   └─────┬──────┘
                   TTL class type     address

- **A** = IPv4 address record. **AAAA** = IPv6. **NS** = nameserver.
- TTLs differ per record type, based on how often that thing moves:
  A record = 60 seconds, NS records = ~155000 seconds (43 hours).
- github.com lists 8 nameservers across TWO providers (NS1 and AWS Route 53),
  spread over .net .com .org .co.uk. If one provider fails, the other answers.
  Design for failure.
- The ADDITIONAL section holds the nameservers' own IPs — "glue records".
  Without them you could not look up the nameserver without DNS, which is
  what you are trying to reach.
- `Query time: 1 msec` = cache. `42 msec` = real network round trip.
- `SERVER: 127.0.0.53` = my machine's own stub resolver, not a remote server.
- `(UDP)` = DNS uses UDP, not TCP. No handshake — one question packet, one
  answer packet. A three-way handshake per lookup would double the cost of
  something that happens billions of times a second. Falls back to TCP only
  when the answer is too big for one UDP packet.

One quirk: in the cached responses, the NS records showed the same TTL as the
A record (41, 16, 1) instead of their real 43 hours. That is my local resolver
caching the whole response as one unit and counting it down together — an
implementation choice of systemd-resolved, not how DNS itself works.