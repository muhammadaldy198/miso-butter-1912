# Midnight pantry rescue card, exact ratios.
import os

ENTRY = """MIDNIGHT MISO-BUTTER EGG RICE (serves 1, 8 minutes)
Pantry: 200g cooked rice (leftover, cold), 2 eggs, 15g butter,
20g white miso, 5g soy sauce, 5g sugar, 2g sesame oil,
1 spring onion or 10g frozen peas, black pepper.

1. Whisk eggs with miso, soy, sugar until no miso lumps remain.
2. Melt butter in a nonstick pan on medium. Add cold rice,
   break every clump, fry 3 minutes until grains separate and
   a few edges turn golden. Cold rice fries; warm rice steams.
3. Push rice to one side. Pour egg mix into the empty half,
   stir 20 seconds into soft curds, then fold through rice.
4. Off heat: sesame oil, peas or spring onion, black pepper.
   Rest 1 minute so residual heat finishes the egg silky.

Pro tip: miso is the salt, the umami, and the sauce in one
spoon, so never add extra salt. If your rice is fresh and
wet, spread it on a plate 10 minutes first or it will clump.
No miso? 10g soy + 5g peanut butter gives the same savoury
body. Eat straight from the pan; it reheats badly."""

# Write the card exactly as judged.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
