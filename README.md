
**1. What is the output range of h1(x) if size = n?**  
h1(x) = x, so the output is the key itself — any integer from 0 to infinity. It is not bounded by n at all.

**2. What is the output range of h2(x) if size = n?**  
h2(x) = x % n, so the output is always in the range [0, n-1], which matches the valid indices of a table of size n.

**3. Why is h2(x) more practical than h1(x)?**  
h1(x) returns the raw key value, which can be much larger than the table size. For example, with size=10 and x=30, h1 returns 30 — which is out of bounds. We have to apply % size manually anyway. h2 does this reduction automatically, always giving a valid index. This makes h2 directly usable as a table index without extra steps.

**4. Give an example where h1(x) produces a collision.**  
With inputs = [3, 7, 12, 18, 25, 30] and size = 5:  
- h1(7) % 5 = 2  
- h1(12) % 5 = 2  
Both 7 and 12 land on index 2 → collision.

**5. Give an example where h2(x) produces a collision.**  
With inputs = [10, 20, 30, 40, 50] and size = 10:  
- h2(10, 10) = 0  
- h2(20, 10) = 0  
- h2(30, 10) = 0  
All five values are multiples of 10, so every one maps to index 0 → collision.

**6. How does the choice of size affect collisions for h1(x)?**  
Since h1 returns x directly and we wrap with % size, a smaller size means more keys share the same remainder → more collisions. A larger size reduces collisions because there are more distinct slots. With size=32 and inputs=[3,7,12,18,25,30], there are zero collisions because all values are already less than 32.

**7. How does the choice of size affect collisions for h2(x)?**  
A smaller size creates fewer buckets, so more keys are likely to share the same index. If the size happens to be a factor of many keys (e.g., size=10 with multiples of 10), almost all keys pile into the same slot. A larger size, especially a prime number, spreads keys more evenly and reduces collisions.

**8. Which function distributes inputs more evenly? Why?**  
Both functions produce the same index when you apply % size to h1, so in practice they are equivalent for integer keys. However, h2 is designed to distribute evenly from the start by mapping directly to [0, n-1]. h1 without modification is just the key itself and doesn't help with distribution at all.

**9. What is the keyspace if size = 10?**  
The keyspace is the set of all possible output values of the hash function. With size=10, h2 can produce {0, 1, 2, 3, 4, 5, 6, 7, 8, 9} — 10 possible slots.