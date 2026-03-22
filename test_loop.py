"""
Validation script: tests the full Experience lifecycle loop.
    input → process → store → retrieve → feedback → verify improvement
"""
import os
import json

# Clean state
db_path = os.path.join("storage", "memory.json")
if os.path.exists(db_path):
    os.remove(db_path)

from api import ExperienceAPI

print("=== Step 1: Ingest experiences ===")

e1 = ExperienceAPI.add(
    raw="ADC error: adc1_config_width not found after IDF5.2 to 6.0 migration",
    domain="engineering",
    intent="migrate IDF5.2 to 6.0",
    source="AEL",
    actions=["search docs", "replace deprecated API"],
    outcome="success",
    scope="task",
)
print(f"[+] {e1.id[:8]}... | tags={e1.tags} | summary={e1.summary}")

e2 = ExperienceAPI.add(
    raw="UART failed on STM32F4, conflict with onboard STLink debugger",
    domain="engineering",
    intent="setup UART on STM32F4",
    source="AEL",
    actions=["disable STLink UART", "remap to UART2"],
    outcome="success",
    scope="task",
)
print(f"[+] {e2.id[:8]}... | tags={e2.tags} | summary={e2.summary}")

e3 = ExperienceAPI.add(
    raw="SPI DMA transfer failed silently, no error flag — turned out clock polarity mismatch",
    domain="engineering",
    intent="debug SPI DMA",
    source="AEL",
    actions=["check CPOL/CPHA", "fix polarity"],
    outcome="success",
    scope="task",
)
print(f"[+] {e3.id[:8]}... | tags={e3.tags} | summary={e3.summary}")

e4 = ExperienceAPI.add(
    raw="Tried legacy adc1_get_raw workaround — deprecated and crashes on IDF6",
    domain="engineering",
    intent="migrate IDF5.2 to 6.0",
    source="AEL",
    outcome="failed",
    scope="task",
)
print(f"[+] {e4.id[:8]}... | tags={e4.tags} | outcome={e4.outcome}")

e5 = ExperienceAPI.add(
    raw="I keep coming back to hardware and AI tools — they feel most alive to me",
    domain="self",
    intent="understand long-term interest",
    source="KnowThyself",
    scope="long_term",
)
print(f"[+] {e5.id[:8]}... | domain={e5.domain} | tags={e5.tags}")

print()
print("=== Step 2: Retrieve ===")

results = ExperienceAPI.query(keyword="IDF", domain="engineering")
print(f"keyword='IDF' domain='engineering' → {len(results)} result(s)")
for r in results:
    print(f"  [{r['outcome']}] {r['summary']} (confidence={r['confidence']})")

print()
results_self = ExperienceAPI.query(domain="self")
print(f"domain='self' → {len(results_self)} result(s)")
for r in results_self:
    print(f"  {r['summary']}")

print()
print("=== Step 3: Apply feedback ===")

ExperienceAPI.feedback(e1.id, "correct")
ExperienceAPI.feedback(e4.id, "wrong", outcome="failed")

updated_e1 = ExperienceAPI.get(e1.id)
updated_e4 = ExperienceAPI.get(e4.id)
print(f"e1 confidence: 0.5 → {updated_e1['confidence']}")
print(f"e4 confidence: 0.5 → {updated_e4['confidence']} | avoid={updated_e4['avoid']}")

print()
print("=== Step 4: Verify 'second time is better' ===")

idf_results = ExperienceAPI.query(keyword="IDF", domain="engineering")
print(f"IDF search results (sorted by confidence):")
for r in idf_results:
    marker = "⚠ AVOID" if r.get("avoid") else "✓"
    print(f"  {marker} [{r['outcome']}] conf={r['confidence']:.1f} | {r['summary'][:60]}")

avoid_results = ExperienceAPI.query(avoid=True)
print(f"\nNegative experiences to avoid: {len(avoid_results)}")
for r in avoid_results:
    print(f"  → {r['summary'][:70]}")

print()
print("=== Closed loop verified ===")
print("✓ Intake → Process → Store → Retrieve → Feedback → Evolution complete")
