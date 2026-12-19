// Count tracked state items by state from the live API (Node 18+).
const res = await fetch("https://aithreads.org/data/state-ai-laws.json");
const { items } = await res.json();
const counts = {};
for (const x of items) counts[x.jurisdiction] = (counts[x.jurisdiction] || 0) + 1;
console.table(Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 10));
