import json
import os
import random
import urllib.request

USERNAME = "Dipaloke-Dutta"
OUTPUT_PATH = "assets/valley.svg"
WIDTH = 900
HEIGHT = 220
GROUND_Y = 178


def get_dino_count(username: str) -> int:
    """Scale herd size (7 to 10 dinos) using public GitHub repository count."""
    url = f"https://api.github.com/users/{username}"
    req = urllib.request.Request(url, headers={"User-Agent": "dino-valley-generator"})
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            repos = int(data.get("public_repos", 7))
            return max(7, min(10, 5 + repos // 3))
    except Exception:
        return 7


def leg_anim(cx: float, cy: float, phase: int = 1, dur: float = 0.36) -> str:
    angle = 24 * phase
    return (
        f'<animateTransform attributeName="transform" type="rotate" '
        f'values="{-angle} {cx} {cy}; {angle} {cx} {cy}; {-angle} {cx} {cy}" '
        f'dur="{dur:.2f}s" repeatCount="indefinite" />'
    )


def build_trex(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -2.5; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <g fill="{accent}">
        {leg_anim(36, 38, -1, dur)}
        <path d="M32 38 L29 49 L25 58 L33 58 L37 48 L39 38 Z" />
      </g>
      <path fill="{color}" d="M4 31 L27 26 L27 38 L4 35 Z" />
      <path fill="{color}" d="M24 23 Q42 17 55 23 L57 40 L25 40 Z" />
      <path fill="{color}" d="M49 24 L55 7 L78 7 L78 16 L63 16 L76 20 L76 24 L54 24 Z" />
      <circle cx="62" cy="11.5" r="1.8" fill="#1e1f29" />
      <path fill="{accent}" d="M55 28 L64 28 L64 32 L61 32 L61 30 L55 30 Z" />
      <g fill="{color}">
        {leg_anim(44, 38, 1, dur)}
        <path d="M41 38 L44 49 L42 58 L50 58 L48 48 L47 38 Z" />
      </g>
    </g>
    """


def build_triceratops(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -2; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <g fill="{accent}">
        {leg_anim(28, 41, -1, dur)}
        <rect x="25" y="40" width="6" height="18" rx="2" />
      </g>
      <g fill="{accent}">
        {leg_anim(50, 41, 1, dur)}
        <rect x="47" y="40" width="6" height="18" rx="2" />
      </g>
      <path fill="{color}" d="M4 36 L22 30 L22 40 Z" />
      <path fill="{color}" d="M20 26 Q40 17 60 26 L62 42 L21 42 Z" />
      <path fill="{accent}" d="M56 26 L53 13 Q64 13 67 24 Z" />
      <path fill="{color}" d="M58 24 L82 28 L82 38 L59 40 Z" />
      <path fill="#f8f8f2" d="M65 22 L87 15 L67 26 Z" />
      <path fill="#f8f8f2" d="M79 28 L88 23 L81 31 Z" />
      <circle cx="67" cy="29" r="1.7" fill="#1e1f29" />
      <g fill="{color}">
        {leg_anim(34, 41, 1, dur)}
        <rect x="31" y="40" width="6.5" height="18" rx="2" />
      </g>
      <g fill="{color}">
        {leg_anim(56, 41, -1, dur)}
        <rect x="53" y="40" width="6.5" height="18" rx="2" />
      </g>
    </g>
    """


def build_brachiosaurus(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -1.8; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <g fill="{accent}">
        {leg_anim(31, 41, -1, dur)}
        <rect x="28" y="40" width="6" height="18" rx="2" />
      </g>
      <g fill="{accent}">
        {leg_anim(51, 41, 1, dur)}
        <rect x="48" y="40" width="6" height="18" rx="2" />
      </g>
      <path fill="{color}" d="M2 45 L26 33 L26 42 Z" />
      <path fill="{color}" d="M24 31 Q42 24 58 31 L59 43 L25 43 Z" />
      <path fill="{color}" d="M50 33 L68 5 L76 7 L58 36 Z" />
      <path fill="{color}" d="M67 4 L83 5 L83 11 L68 11 Z" />
      <circle cx="75" cy="7.5" r="1.5" fill="#1e1f29" />
      <g fill="{color}">
        {leg_anim(37, 41, 1, dur)}
        <rect x="34" y="40" width="6.5" height="18" rx="2" />
      </g>
      <g fill="{color}">
        {leg_anim(56, 41, -1, dur)}
        <rect x="53" y="40" width="6.5" height="18" rx="2" />
      </g>
    </g>
    """


def build_velociraptor(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -3; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <g fill="{accent}">
        {leg_anim(37, 35, -1, dur)}
        <path d="M35 35 L31 47 L28 58 L34 58 L38 47 L40 35 Z" />
      </g>
      <path fill="{color}" d="M2 29 L29 27 L29 33 L2 32 Z" />
      <path fill="{color}" d="M27 26 L53 23 L54 35 L28 35 Z" />
      <path fill="{color}" d="M49 24 L59 13 L75 15 L73 20 L55 26 Z" />
      <circle cx="62" cy="16" r="1.6" fill="#1e1f29" />
      <path fill="{accent}" d="M52 29 L61 33 L58 36" />
      <g fill="{color}">
        {leg_anim(43, 35, 1, dur)}
        <path d="M41 35 L45 47 L43 58 L49 58 L48 47 L46 35 Z" />
      </g>
    </g>
    """


def build_stegosaurus(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -1.8; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <g fill="{accent}">
        <polygon points="24,31 28,21 32,30" />
        <polygon points="32,27 37,15 42,26" />
        <polygon points="42,26 47,15 52,27" />
        <polygon points="52,29 56,20 60,31" />
      </g>
      <g fill="{accent}">
        {leg_anim(30, 41, -1, dur)}
        <rect x="27" y="40" width="6" height="18" rx="2" />
      </g>
      <g fill="{accent}">
        {leg_anim(52, 41, 1, dur)}
        <rect x="49" y="40" width="6" height="18" rx="2" />
      </g>
      <path fill="{color}" d="M4 34 L23 33 L23 41 L4 38 Z" />
      <line x1="7" y1="34" x2="4" y2="28" stroke="#f8f8f2" stroke-width="2" />
      <line x1="12" y1="34" x2="10" y2="28" stroke="#f8f8f2" stroke-width="2" />
      <path fill="{color}" d="M21 41 Q42 20 64 41 Z" />
      <path fill="{color}" d="M62 35 L78 36 L78 42 L62 42 Z" />
      <circle cx="72" cy="38" r="1.4" fill="#1e1f29" />
      <g fill="{color}">
        {leg_anim(36, 41, 1, dur)}
        <rect x="33" y="40" width="6.5" height="18" rx="2" />
      </g>
      <g fill="{color}">
        {leg_anim(57, 41, -1, dur)}
        <rect x="54" y="40" width="6.5" height="18" rx="2" />
      </g>
    </g>
    """


def build_ankylosaurus(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -1.5; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <g fill="{accent}">
        {leg_anim(30, 42, -1, dur)}
        <rect x="27" y="41" width="6" height="17" rx="2" />
      </g>
      <g fill="{accent}">
        {leg_anim(52, 42, 1, dur)}
        <rect x="49" y="41" width="6" height="17" rx="2" />
      </g>
      <!-- Clubbed Tail -->
      <path fill="{color}" d="M8 38 L24 36 L24 41 L8 41 Z" />
      <ellipse cx="6" cy="39.5" rx="5.5" ry="4" fill="{accent}" />
      <!-- Armored Carapace & Spikes -->
      <path fill="{color}" d="M21 42 Q42 24 63 42 Z" />
      <path fill="{accent}" d="M27 33 L30 27 L33 33 M38 30 L41 24 L44 30 M49 32 L52 26 L55 32" />
      <!-- Armored Head -->
      <path fill="{color}" d="M61 34 L77 35 L77 42 L61 42 Z" />
      <circle cx="71" cy="37.5" r="1.5" fill="#1e1f29" />
      <g fill="{color}">
        {leg_anim(36, 42, 1, dur)}
        <rect x="33" y="41" width="6.5" height="17" rx="2" />
      </g>
      <g fill="{color}">
        {leg_anim(57, 42, -1, dur)}
        <rect x="54" y="41" width="6.5" height="17" rx="2" />
      </g>
    </g>
    """


def build_spinosaurus(color: str, accent: str, dur: float) -> str:
    return f"""
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -2.2; 0 0" dur="{dur/2:.2f}s" repeatCount="indefinite" />
      <!-- Dorsal Sail -->
      <path fill="{accent}" d="M24 27 Q39 4 54 26 Z" />
      <line x1="33" y1="26" x2="34" y2="12" stroke="{color}" stroke-width="1.5" />
      <line x1="39" y1="26" x2="39" y2="9" stroke="{color}" stroke-width="1.5" />
      <line x1="45" y1="26" x2="44" y2="12" stroke="{color}" stroke-width="1.5" />
      <g fill="{accent}">
        {leg_anim(35, 38, -1, dur)}
        <path d="M32 38 L29 49 L26 58 L33 58 L36 48 L38 38 Z" />
      </g>
      <!-- Long Tail, Body & Crocodilian Snout -->
      <path fill="{color}" d="M2 31 L26 27 L26 37 L2 34 Z" />
      <path fill="{color}" d="M24 25 Q40 20 55 25 L56 39 L25 39 Z" />
      <path fill="{color}" d="M51 25 L60 14 L82 16 L82 20 L62 21 L78 23 L78 26 L54 26 Z" />
      <circle cx="62" cy="17" r="1.6" fill="#1e1f29" />
      <g fill="{color}">
        {leg_anim(43, 38, 1, dur)}
        <path d="M40 38 L43 49 L41 58 L48 58 L47 48 L46 38 Z" />
      </g>
    </g>
    """


def build_egg_nest(x: int, color: str, spot: str, delay: float) -> str:
    return f"""
    <g transform="translate({x}, {GROUND_Y - 14})">
      <!-- Twigs Nest -->
      <ellipse cx="14" cy="14" rx="16" ry="4" fill="#6272a4" opacity="0.65" />
      <path d="M1 13 Q14 18 27 13" stroke="#ffb86c" stroke-width="2" fill="none" opacity="0.7" />
      <!-- Wobbling Species Egg -->
      <g>
        <animateTransform attributeName="transform" type="rotate"
          values="-5 14 13; 5 14 13; -3 14 13; 0 14 13; 0 14 13"
          dur="3.4s" begin="{delay}s" repeatCount="indefinite" />
        <ellipse cx="14" cy="7" rx="7.5" ry="10" fill="{color}" />
        <circle cx="11.5" cy="5" r="1.8" fill="{spot}" opacity="0.85" />
        <circle cx="16.5" cy="9" r="2.1" fill="{spot}" opacity="0.85" />
      </g>
    </g>
    """


def generate_svg() -> str:
    random.seed(42)
    dino_count = get_dino_count(USERNAME)

    stars = []
    for _ in range(42):
        sx = random.randint(15, WIDTH - 15)
        sy = random.randint(12, 108)
        sr = round(random.uniform(0.8, 2.0), 1)
        opacity = round(random.uniform(0.35, 0.95), 2)
        stars.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#f8f8f2" opacity="{opacity}" />')

    ground_details = []
    for offset in (0, WIDTH):
        for x in range(20, WIDTH, 45):
            gx = x + offset
            gy = GROUND_Y + random.randint(6, 28)
            gw = random.randint(6, 18)
            ground_details.append(
                f'<rect x="{gx}" y="{gy}" width="{gw}" height="2.5" rx="1.2" fill="#6272a4" opacity="0.55" />'
            )
            if x % 90 == 20:
                ground_details.append(
                    f'<path d="M{gx} {GROUND_Y} L{gx-3} {GROUND_Y-7} M{gx+3} {GROUND_Y} L{gx+5} {GROUND_Y-8}" '
                    f'stroke="#50fa7b" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />'
                )

    species_catalog = [
        ("trex", build_trex, "#ff5555", "#bd3b3b", 0.36, 13.5, 1.04),
        ("velociraptor", build_velociraptor, "#50fa7b", "#2ea853", 0.26, 9.5, 0.84),
        ("triceratops", build_triceratops, "#bd93f9", "#8963c7", 0.38, 15.0, 0.96),
        ("brachiosaurus", build_brachiosaurus, "#8be9fd", "#52b3c7", 0.46, 18.0, 1.14),
        ("stegosaurus", build_stegosaurus, "#ffb86c", "#c98742", 0.40, 16.5, 0.95),
        ("ankylosaurus", build_ankylosaurus, "#2de2e6", "#198c8f", 0.42, 17.2, 0.92),
        ("spinosaurus", build_spinosaurus, "#ff79c6", "#b53f84", 0.35, 14.2, 1.05),
    ]

    dinos_svg = []
    for i in range(dino_count):
        _, builder, color, accent, leg_dur, run_dur, scale = species_catalog[i % len(species_catalog)]
        delay = -round((run_dur / dino_count) * i + (i * 1.1), 2)
        y_pos = round(GROUND_Y - (58 * scale) + (i % 3) * 2.5, 1)
        sprite = builder(color, accent, leg_dur)

        dinos_svg.append(f"""
        <g>
          <animateTransform attributeName="transform" type="translate"
            from="-130 {y_pos}" to="{WIDTH + 40} {y_pos}"
            dur="{run_dur}s" begin="{delay}s" repeatCount="indefinite" />
          <g transform="scale({scale})">
            {sprite}
          </g>
        </g>
        """)

    nests_svg = [
        build_egg_nest(145, "#f8f8f2", "#ff5555", 0.2),
        build_egg_nest(465, "#f1fa8c", "#50fa7b", 1.1),
        build_egg_nest(745, "#f8f8f2", "#bd93f9", 2.0),
    ]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" role="img" aria-label="Animated Dinosaur Valley">
  <defs>
    <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#191a24" />
      <stop offset="65%" stop-color="#282a36" />
      <stop offset="100%" stop-color="#343746" />
    </linearGradient>
    <linearGradient id="groundGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#44475a" />
      <stop offset="100%" stop-color="#282a36" />
    </linearGradient>
    <clipPath id="bannerClip">
      <rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" rx="10" />
    </clipPath>
  </defs>

  <g clip-path="url(#bannerClip)">
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#skyGrad)" />
    {''.join(stars)}

    <circle cx="790" cy="44" r="18" fill="#f1fa8c" opacity="0.85" />
    <circle cx="798" cy="39" r="15" fill="#21222c" />

    <polygon points="70,178 185,82 300,178" fill="#21222c" />
    <polygon points="168,96 185,82 202,96 192,100 185,94 177,100" fill="#ff5555" opacity="0.75" />
    <polygon points="240,178 390,99 540,178" fill="#1e1f29" />
    <polygon points="510,178 660,90 810,178" fill="#21222c" />
    <polygon points="643,104 660,90 677,104" fill="#bd93f9" opacity="0.35" />

    <rect x="0" y="{GROUND_Y}" width="{WIDTH}" height="{HEIGHT - GROUND_Y}" fill="url(#groundGrad)" />
    <line x1="0" y1="{GROUND_Y}" x2="{WIDTH}" y2="{GROUND_Y}" stroke="#6272a4" stroke-width="2" />

    <g>
      <animateTransform attributeName="transform" type="translate"
        from="0 0" to="-{WIDTH} 0" dur="12s" repeatCount="indefinite" />
      {''.join(ground_details)}
    </g>

    {''.join(nests_svg)}
    {''.join(dinos_svg)}

    <g transform="translate(16, 14)">
      <rect width="214" height="24" rx="12" fill="#191a24" stroke="#44475a" stroke-width="1" opacity="0.9" />
      <text x="107" y="16" fill="#f8f8f2" font-family="ui-monospace, SFMono-Regular, Menlo, monospace"
            font-size="11" font-weight="600" text-anchor="middle">
        🦖 DINO VALLEY • {dino_count} SPECIES ACTIVE
      </text>
    </g>
  </g>
</svg>
"""


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    svg_content = generate_svg()
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Generated {OUTPUT_PATH}")